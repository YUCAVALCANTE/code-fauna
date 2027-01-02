-- Teste do tempo mínimo do certificado (decisão 0055). Roda num Postgres de teste, nunca no banco real:
--   createdb cf && psql -v ON_ERROR_STOP=1 -d cf -f testes/tempo-minimo.sql
-- Imita o mínimo do Supabase, instala supabase/certificados.sql por cima de um banco que já tinha gente jogando e confere os casos.
\set ON_ERROR_STOP on
\set QUIET on
do $$ begin
  if not exists (select from pg_roles where rolname = 'anon') then create role anon nologin; end if;
  if not exists (select from pg_roles where rolname = 'authenticated') then create role authenticated nologin; end if;
end $$;
create schema if not exists auth;
create or replace function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true), '')::uuid $$;
grant usage on schema auth, public to anon, authenticated;
set search_path = auth;
create table if not exists users (id uuid primary key, email text, created_at timestamptz default now());
alter table users enable row level security;
create policy so_a_propria on users for select to authenticated using (auth.uid() = id);
reset search_path;

-- Três formatos de progresso: missoes (quase todos), done (Coral.py) e feitas (Hermit.rs)
create table public.progresso_r (user_id uuid primary key references auth.users(id) on delete cascade, dados jsonb not null default '{}', atualizado timestamptz default now());
alter table public.progresso_r enable row level security;
create policy so_a_propria on public.progresso_r for all to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
grant select, insert, update, delete on public.progresso_r to authenticated;
create table public.progresso (user_id uuid primary key references auth.users(id) on delete cascade, dados jsonb not null default '{}', atualizado timestamptz default now());
alter table public.progresso enable row level security;
create policy so_a_propria on public.progresso for all to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
grant select, insert, update, delete on public.progresso to authenticated;
create table public.progresso_rs (user_id uuid primary key references auth.users(id) on delete cascade, dados jsonb not null default '{}', atualizado timestamptz default now());
alter table public.progresso_rs enable row level security;
create policy so_a_propria on public.progresso_rs for all to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
grant select, insert, update, delete on public.progresso_rs to authenticated;

create schema if not exists teste;
grant usage on schema teste to authenticated;
-- n missões concluídas; em = data de conclusão, ou nulo
create or replace function teste.missoes(n int, em timestamptz default null) returns jsonb language sql as $$
  select jsonb_build_object('v', 1, 'missoes', jsonb_object_agg('m' || g, jsonb_strip_nulls(jsonb_build_object('concluida', true,
    'concluidaEm', (extract(epoch from em) * 1000)::bigint)))) from generate_series(1, n) g $$;
create or replace function teste.feitos(n int, chave text) returns jsonb language sql as $$
  select jsonb_build_object(chave, jsonb_object_agg('l' || g, true)) from generate_series(1, n) g $$;
create or replace function teste.pessoa(n int) returns uuid language sql immutable as $$ select ('00000000-0000-0000-0000-' || lpad(n::text, 12, '0'))::uuid $$;
-- Emite como a pessoa n e devolve o código ou o erro com o detalhe
create or replace function teste.emitir(n int, jogo text, nome text default 'Pessoa Teste') returns text language plpgsql as $$
declare d text; begin
  perform set_config('request.jwt.claim.sub', teste.pessoa(n)::text, true);
  return public.emitir_certificado(jogo, nome) ->> 'codigo';
exception when others then get stacked diagnostics d = pg_exception_detail; return sqlerrm || ' ' || d; end $$;
create or replace function teste.confere(caso text, ok boolean, visto text default '') returns void language plpgsql as $$
begin if ok is true then raise notice 'ok     %', caso; else raise exception 'FALHOU %: %', caso, visto; end if; end $$;

-- ---------- Banco como estava antes da regra ----------
insert into auth.users (id, created_at) select teste.pessoa(g), now() from generate_series(1, 20) g on conflict do nothing;
update auth.users set created_at = now() - interval '3 days' where id = teste.pessoa(3);
insert into public.progresso_r values (teste.pessoa(1), teste.missoes(37)), (teste.pessoa(2), teste.missoes(5)), (teste.pessoa(3), teste.missoes(5)) on conflict do nothing;

\i supabase/certificados.sql
\i supabase/certificados.sql

-- Cadastro: o mínimo do R é 37 itens e 240 minutos
select teste.confere('R pede 4 horas', minutos_minimos = 240) from public.certificado_cursos where jogo = 'r';
select teste.confere('relógio ligado nas três tabelas', count(*) = 3) from pg_trigger where tgname = 'certificado_relogio' and tgrelid in ('public.progresso_r'::regclass, 'public.progresso'::regclass, 'public.progresso_rs'::regclass);

set role authenticated;
-- 1. Curso completo antes da regra: emite na hora, e reemite com o mesmo código
select teste.emitir(1, 'r') as c1 \gset
select teste.confere('curso completo antes da regra emite na hora', :'c1' like 'CF-PCK-%', :'c1');
select teste.confere('reemitir devolve o mesmo código', teste.emitir(1, 'r', 'Outro Nome') = :'c1');
-- 2. Quem já tem certificado reemite mesmo com o progresso apagado
select set_config('request.jwt.claim.sub', teste.pessoa(1)::text, false) \g /dev/null
delete from public.progresso_r where user_id = teste.pessoa(1);
select teste.confere('reemite sem progresso salvo', teste.emitir(1, 'r') = :'c1');
-- 3. Progresso forjado de uma vez, conta nova: barrado, com o tempo que falta
select set_config('request.jwt.claim.sub', teste.pessoa(4)::text, false) \g /dev/null
insert into public.progresso_r values (teste.pessoa(4), teste.missoes(37, now()));
select teste.emitir(4, 'r') as c4 \gset
select teste.confere('progresso forjado é barrado', :'c4' like 'tempo_minimo%"minutos" : 240%', :'c4');
select teste.confere('diz quantos segundos faltam', (regexp_match(:'c4', 'falta_segundos" : (\d+)'))[1]::int between 14300 and 14400, :'c4');
-- 4. Forjar a coluna "atualizado", ou apagar e gravar de novo, não adianta
update public.progresso_r set atualizado = '2020-01-01' where user_id = teste.pessoa(4);
delete from public.progresso_r where user_id = teste.pessoa(4);
insert into public.progresso_r values (teste.pessoa(4), teste.missoes(37, '2020-01-01'), '2020-01-01');
select teste.confere('data velha forjada não adianta', teste.emitir(4, 'r') like 'tempo_minimo%');
-- 5. Ninguém mexe no relógio pelo navegador
do $$ begin
  begin insert into public.certificado_relogio values (teste.pessoa(4), 'progresso_r', '2020-01-01'); raise exception 'FALHOU: gravou no relógio'; exception when insufficient_privilege then null; end;
  begin update public.certificado_relogio set inicio = '2020-01-01'; raise exception 'FALHOU: mudou o relógio'; exception when insufficient_privilege then null; end;
  begin delete from public.certificado_relogio; raise exception 'FALHOU: apagou o relógio'; exception when insufficient_privilege then null; end;
  begin update public.certificado_cursos set minutos_minimos = 0; raise exception 'FALHOU: mudou o mínimo'; exception when insufficient_privilege then null; end;
  begin perform public._inicio_do_relogio('{}'); raise exception 'FALHOU: chamou função interna'; exception when insufficient_privilege then null; end;
  perform teste.confere('relógio, mínimo e funções internas fechados ao navegador', true);
end $$;
select teste.confere('cada pessoa só vê o próprio relógio', count(*) = 1) from public.certificado_relogio;
-- 6. Curso incompleto continua dizendo quantos itens faltam
select set_config('request.jwt.claim.sub', teste.pessoa(5)::text, false) \g /dev/null
insert into public.progresso_r values (teste.pessoa(5), teste.missoes(36));
select teste.confere('curso incompleto vem antes do tempo', teste.emitir(5, 'r') like 'curso_incompleto%36%37%');
-- 7. Curso pela metade antes da regra: conta nova espera; conta de três dias não
select set_config('request.jwt.claim.sub', teste.pessoa(2)::text, false) \g /dev/null
update public.progresso_r set dados = teste.missoes(37) where user_id = teste.pessoa(2);
select teste.confere('metade do curso com conta de hoje espera', teste.emitir(2, 'r') like 'tempo_minimo%');
select set_config('request.jwt.claim.sub', teste.pessoa(3)::text, false) \g /dev/null
update public.progresso_r set dados = teste.missoes(37) where user_id = teste.pessoa(3);
select teste.confere('metade do curso com conta de três dias emite', teste.emitir(3, 'r') like 'CF-PCK-%');
reset role;

-- 8. Quem jogou em dezembro sem conta e só agora entrou: emite na hora, nos formatos de todos os jogos (até 31/03/2027)
insert into public.progresso_r values
  (teste.pessoa(6), teste.missoes(37, '2026-12-20 15:00+00')),
  (teste.pessoa(7), teste.missoes(37) || '{"dias": [20807, 20819]}');
insert into public.progresso values
  (teste.pessoa(8), teste.feitos(48, 'done') || '{"last": "2026-12-9"}'),
  (teste.pessoa(9), teste.feitos(48, 'done') || jsonb_build_object('quando', jsonb_build_object('l1', (extract(epoch from timestamptz '2026-12-30') * 1000)::bigint)));
insert into public.progresso_rs values (teste.pessoa(10), teste.feitos(77, 'feitas') || '{"dias": {"2026-12-15": 3}}');
-- o aparelho novo entra primeiro, vazio; o antigo, com o estudo de dezembro, entra depois
insert into public.progresso_r values (teste.pessoa(11), '{}');
update public.progresso_r set dados = teste.missoes(37, '2026-12-20 15:00+00') where user_id = teste.pessoa(11);
set role authenticated;
select teste.confere('estudo de dezembro sem conta, pessoa ' || n || ' (' || j || ')',
  case when now() < '2027-04-01 03:00+00' then teste.emitir(n, j) like 'CF-%' else teste.emitir(n, j) like 'tempo_minimo%' end, teste.emitir(n, j))
from (values (6, 'r'), (7, 'r'), (8, 'py'), (9, 'py'), (10, 'rs'), (11, 'r')) v(n, j);
reset role;

-- 9. Datas estragadas não travam o salvamento, e não valem como estudo antigo
insert into public.progresso_r values (teste.pessoa(12), '{"missoes": {"a": {"concluidaEm": "xx"}, "b": 3, "c": null}, "dias": ["2026-12-99", null, 1e99], "last": {"x": 1}, "quando": [1]}'), (teste.pessoa(13), '[]'), (teste.pessoa(14), 'null');
select teste.confere('progresso estragado é salvo e conta de agora', count(*) = 3 and bool_and(inicio > now() - interval '1 minute'))
  from public.certificado_relogio where user_id in (teste.pessoa(12), teste.pessoa(13), teste.pessoa(14));
-- 10. Passado o tempo mínimo, emite; um minuto antes, não
update public.certificado_relogio set inicio = now() - interval '239 minutes' where user_id = teste.pessoa(4);
select teste.confere('com 239 minutos ainda espera', teste.emitir(4, 'r') like 'tempo_minimo%');
update public.certificado_relogio set inicio = now() - interval '240 minutes' where user_id = teste.pessoa(4);
select teste.confere('com 240 minutos emite', teste.emitir(4, 'r') like 'CF-PCK-%');
-- 11. Curso novo ganha o relógio sozinho
create table if not exists public.progresso_novo (user_id uuid primary key references auth.users(id) on delete cascade, dados jsonb not null default '{}');
alter table public.progresso_novo enable row level security;
create policy t on public.progresso_novo for all to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
alter table public.certificado_cursos drop constraint certificado_cursos_tabela_check;
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo) values ('novo', 'NOV', 'Novo', 'New', 'progresso_novo', 'missoes', 'concluida', 2)
  on conflict (jogo) do update set tabela = excluded.tabela;
insert into public.progresso_novo values (teste.pessoa(15), teste.missoes(2));
select teste.confere('curso novo já nasce com 2 horas de mínimo', teste.emitir(15, 'novo') like 'tempo_minimo%"minutos" : 120%');
-- 12. Apagar a conta apaga o relógio
delete from auth.users where id = teste.pessoa(4);
select teste.confere('apagar a conta apaga o relógio', count(*) = 0) from public.certificado_relogio where user_id = teste.pessoa(4);
-- 13. O nome do certificado: 2 correções, até 7 dias depois da emissão
insert into auth.users (id) values (teste.pessoa(21)), (teste.pessoa(22));
insert into public.certificados (codigo, user_id, jogo, nome, emitido_em) values (public._codigo_certificado('PCK'), teste.pessoa(21), 'r', 'Ana Um', now()), (public._codigo_certificado('PCK'), teste.pessoa(22), 'r', 'Bia Um', now() - interval '8 days');
create or replace function teste.nome(n int, nome text) returns text language plpgsql as $$
declare r json; begin perform set_config('request.jwt.claim.sub', teste.pessoa(n)::text, true); r := public.emitir_certificado('r', nome); return (r ->> 'nome') || '|' || (r ->> 'nome_mantido'); end $$;
select teste.confere('mesmo nome não gasta correção', teste.nome(21, 'Ana Um') = 'Ana Um|false');
select teste.confere('1ª correção vale', teste.nome(21, 'Ana Dois') = 'Ana Dois|false');
select teste.confere('2ª correção vale', teste.nome(21, 'Ana Tres') = 'Ana Tres|false');
select teste.confere('a 3ª mantém o nome e avisa', teste.nome(21, 'Outra Pessoa') = 'Ana Tres|true');
select teste.confere('depois de 7 dias não muda mais', teste.nome(22, 'Outra Pessoa') = 'Bia Um|true');
\echo Tudo certo.
