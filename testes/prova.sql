-- Teste da prova do certificado (decisão 0056). Roda depois de testes/tempo-minimo.sql, no mesmo banco de teste:
--   psql -d cf -f testes/prova.sql
-- As perguntas daqui são inventadas; as de verdade ficam só no Supabase.
\set ON_ERROR_STOP on
\set QUIET on
insert into public.certificado_perguntas (id, jogo, grupo, dados)
select format('t-%s-%s', g, n), 'r', g, jsonb_build_object('tema', jsonb_build_object('pt', 'Assunto ' || g, 'en', 'Topic ' || g), 'codigo', null,
  'pergunta', jsonb_build_object('pt', 'P' || g, 'en', 'Q' || g), 'certa', 0,
  'opcoes', (select jsonb_agg(jsonb_build_object('pt', x, 'en', x)) from unnest(array['CERTA', 'e1', 'e2', 'e3']) x))
from generate_series(1, 10) g, generate_series(1, 3) n;
update public.certificado_cursos set prova_minimo = 7 where jogo = 'r';
insert into auth.users (id) select teste.pessoa(g) from generate_series(30, 35) g;

create or replace function teste.como(n int) returns void language sql as $$ select set_config('request.jwt.claim.sub', teste.pessoa(n)::text, false) $$;
create or replace function teste.comecar(n int, jogo text default 'r') returns json language plpgsql as $$
declare d text; begin perform teste.como(n); return public.comecar_prova(jogo);
exception when others then get stacked diagnostics d = pg_exception_detail; return json_build_object('erro', sqlerrm, 'detalhe', d); end $$;
-- Responde acertando as k primeiras, pelo texto das opções que o navegador vê
create or replace function teste.entregar(n int, pr json, k int) returns json language plpgsql as $$
begin perform teste.como(n); return public.entregar_prova((pr ->> 'prova')::uuid, (select array_agg(case when i <= k then certa else (certa + 1) % 4 end order by i)
  from (select i, (select o.n::int - 1 from json_array_elements(q -> 'opcoes') with ordinality o(x, n) where x ->> 'pt' = 'CERTA') as certa
          from json_array_elements(pr -> 'perguntas') with ordinality t(q, i)) z));
exception when others then return json_build_object('erro', sqlerrm); end $$;
create or replace function teste.volta_no_tempo(n int, i interval) returns void language sql security definer as $$
  update public.certificado_provas set criada_em = criada_em - i, enviada_em = enviada_em - i where user_id = teste.pessoa(n) $$;
-- curso completo e tempo cumprido (30 a 33); curso incompleto (34); tempo não cumprido (35)
insert into public.progresso_r select teste.pessoa(g), teste.missoes(case when g = 34 then 20 else 37 end) from generate_series(30, 35) g;
update public.certificado_relogio set inicio = now() - interval '5 hours' where user_id in (select teste.pessoa(g) from generate_series(30, 34) g);

set role authenticated;
select teste.confere('sem passar na prova, não emite', teste.emitir(30, 'r') like 'prova_pendente%');
select teste.confere('quem já tinha certificado não faz prova', teste.emitir(1, 'r') like 'CF-PCK-%');
select teste.confere('curso sem prova segue como antes', teste.comecar(30, 'py') ->> 'erro' = 'curso_sem_prova');
select teste.confere('curso incompleto não vê a prova', teste.comecar(34) ->> 'erro' = 'curso_incompleto');
select teste.confere('antes do tempo mínimo não vê a prova', teste.comecar(35) ->> 'erro' = 'tempo_minimo');
select teste.comecar(30) as p \gset
select teste.confere('a prova tem 10 perguntas de 4 opções', json_array_length(:'p'::json -> 'perguntas') = 10 and json_array_length(:'p'::json -> 'perguntas' -> 0 -> 'opcoes') = 4);
select teste.confere('o gabarito, os códigos e o assunto não vão para o navegador', :'p' !~ 'certa"|tema|Assunto|"t-');
select teste.confere('as opções vêm embaralhadas', count(distinct x.n) > 1, :'p') from json_array_elements(:'p'::json -> 'perguntas') q, lateral (select o.n from json_array_elements(q -> 'opcoes') with ordinality o(v, n) where v ->> 'pt' = 'CERTA') x;
select teste.confere('recarregar devolve a mesma prova', teste.comecar(30)::text = :'p');
select teste.confere('outra pessoa não entrega por mim', teste.entregar(31, :'p'::json, 10) ->> 'erro' = 'prova_nao_encontrada');
select teste.como(30) \g /dev/null
do $$ begin
  begin perform 1 from public.certificado_perguntas; raise exception 'FALHOU: leu as perguntas'; exception when insufficient_privilege then null; end;
  begin perform 1 from public.certificado_provas; raise exception 'FALHOU: leu as provas'; exception when insufficient_privilege then null; end;
  begin update public.certificado_provas set aprovada = true; raise exception 'FALHOU: aprovou pelo navegador'; exception when insufficient_privilege then null; end;
  begin insert into public.certificado_provas (user_id, jogo, perguntas, aprovada) values (teste.pessoa(30), 'r', '[]', true); raise exception 'FALHOU: criou prova aprovada'; exception when insufficient_privilege then null; end;
  begin perform public.entregar_prova((select (public.comecar_prova('r') ->> 'prova')::uuid), array[0, 1]); raise exception 'FALHOU: aceitou prova pela metade'; exception when raise_exception then if sqlerrm <> 'prova_incompleta' then raise; end if; end;
  perform teste.confere('perguntas e provas fechadas ao navegador', true);
end $$;
select teste.entregar(30, :'p'::json, 6) as r \gset
select teste.confere('6 acertos não passam, com 4 assuntos a rever', :'r'::json ->> 'aprovada' = 'false' and :'r'::json ->> 'acertos' = '6' and json_array_length(:'r'::json -> 'rever') = 4, :'r');
select teste.confere('o resultado não traz respostas', :'r' !~ 'CERTA');
select teste.confere('entregar de novo não muda a nota', teste.entregar(30, :'p'::json, 10) ->> 'acertos' = '6');
select teste.confere('reprovada, continua sem certificado', teste.emitir(30, 'r') like 'prova_pendente%');
select teste.confere('o pedido do certificado já diz que há espera', e like 'prova_pendente%', e) from teste.emitir(30, 'r') e;
select teste.confere('a próxima abre em uma hora, e a espera mostra a nota e os assuntos', e ->> 'erro' = 'prova_espera' and (e ->> 'detalhe')::json ->> 'acertos' = '6'
  and json_array_length((e ->> 'detalhe')::json -> 'rever') = 4 and ((e ->> 'detalhe')::json ->> 'espera_segundos')::int between 3500 and 3600, e::text) from teste.comecar(30) e;
select teste.volta_no_tempo(30, interval '61 minutes') \g /dev/null
select teste.comecar(30) as p2 \gset
select teste.confere('depois de uma hora, vem outra prova', :'p2'::json ->> 'prova' <> :'p'::json ->> 'prova');
reset role;
select teste.confere('a prova nova não repete perguntas da anterior', count(*) = 20) from (select distinct q ->> 'id' from public.certificado_provas, jsonb_array_elements(perguntas) q where user_id = teste.pessoa(30)) x;
set role authenticated;
select teste.confere('7 acertos passam', teste.entregar(30, :'p2'::json, 7) ->> 'aprovada' = 'true');
select teste.confere('aprovada, emite', teste.emitir(30, 'r') like 'CF-PCK-%');
select teste.confere('quem passou não faz outra', teste.comecar(30) ->> 'aprovada' = 'true');
-- respostas em branco ou fora do intervalo contam como erro
select teste.comecar(32) as p3 \gset
select teste.como(32) \g /dev/null
select teste.confere('resposta em branco ou inválida é erro', public.entregar_prova((:'p3'::json ->> 'prova')::uuid, array[null, -1, -2, -3, -4, 4, 99, null, -1, 7]) ->> 'acertos' = '0');
-- prova aberta há mais de um dia vence
select teste.comecar(33) as p4 \gset
select teste.volta_no_tempo(33, interval '25 hours') \g /dev/null
select teste.confere('prova de ontem não pode mais ser entregue', teste.entregar(33, :'p4'::json, 10) ->> 'erro' = 'prova_vencida');
select teste.confere('e dá lugar a outra', teste.comecar(33) ->> 'prova' <> :'p4'::json ->> 'prova');
-- a espera cresce: 1, 4 e 24 horas
select teste.comecar(31) as q1 \gset
select teste.confere('1ª reprovação: 1 hora', teste.entregar(31, :'q1'::json, 0) ->> 'espera_segundos' = '3600');
select teste.volta_no_tempo(31, interval '61 minutes') \g /dev/null
select teste.comecar(31) as q2 \gset
select teste.confere('2ª: 4 horas', teste.entregar(31, :'q2'::json, 0) ->> 'espera_segundos' = '14400');
select teste.volta_no_tempo(31, interval '241 minutes') \g /dev/null
select teste.comecar(31) as q3 \gset
-- mexer no banco com a prova aberta não muda a prova: o mínimo e as perguntas são os do sorteio
reset role;
update public.certificado_cursos set prova_minimo = 0 where jogo = 'r';
delete from public.certificado_perguntas where jogo = 'r' and grupo = 1;
update public.certificado_perguntas set dados = jsonb_set(dados, '{certa}', '2') where jogo = 'r';
set role authenticated;
select teste.entregar(31, :'q3'::json, 6) as r3 \gset
select teste.confere('prova aberta guarda as perguntas e o mínimo do sorteio', :'r3'::json ->> 'acertos' = '6' and :'r3'::json ->> 'aprovada' = 'false', :'r3');
select teste.confere('3ª: 24 horas', :'r3'::json ->> 'espera_segundos' = '86400');
reset role;
select teste.confere('estado: espera, aberta e sem prova', (public._prova_estado(teste.pessoa(31), c) -> 'espera' ->> 'acertos') = '6' and public._prova_estado(teste.pessoa(33), c) ->> 'aberta' = 'true'
  and public._prova_estado(teste.pessoa(1), c)::text like '%"aberta" : false, "espera" : null%', public._prova_estado(teste.pessoa(1), c)::text) from public.certificado_cursos c where jogo = 'r';
\echo Prova: tudo certo.
