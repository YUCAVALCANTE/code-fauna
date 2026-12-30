-- =====================================================================
-- Code Fauna · Certificados com código de validação
-- Projeto Supabase único (o mesmo de todos os jogos). Pode rodar mais de uma vez.
--
-- Como funciona:
--   1. A pessoa entra com a conta Code Fauna e conclui o curso no jogo.
--   2. O jogo chama emitir_certificado(jogo, nome). O banco confere, do lado do
--      servidor, o progresso salvo na tabela do jogo. Se o curso estiver completo,
--      grava o certificado com um código único (ex.: CF-HRS-7K3Q-92XM).
--      Uma conta tem no máximo um certificado por curso; emitir de novo devolve o mesmo
--      código (e corrige o nome, se mudou).
--   3. Qualquer pessoa confere o código em yucavalcante.com/code-fauna/validar/,
--      que chama validar_certificado(codigo) e vê só nome, curso e data.
--
-- Ninguém grava na tabela certificados direto do navegador: não há política de
-- insert/update/delete. Só as funções abaixo (security definer) escrevem.
-- =====================================================================

-- ---------- Regras de conclusão de cada curso ----------
-- tabela: tabela de progresso do jogo. chave: campo do JSON "dados" que guarda os itens
-- feitos (um objeto { id: {...} }). campo_ok: se preenchido, só conta itens em que esse
-- campo é true; se vazio, conta todas as chaves. minimo: quantos itens fecham o curso.
create table if not exists public.certificado_cursos (
  jogo      text primary key,
  sigla     text not null unique check (sigla ~ '^[A-Z]{2,4}$'),
  curso_pt  text not null,
  curso_en  text not null,
  tabela    text not null check (tabela in ('progresso', 'progresso_web', 'progresso_sepia', 'progresso_rs',
                                            'progresso_sql', 'progresso_flow', 'progresso_sec', 'progresso_net',
                                            'progresso_sh', 'progresso_math', 'progresso_ux', 'progresso_stat',
                                            'progresso_alg', 'progresso_sys', 'progresso_money', 'progresso_fin',
                                            'progresso_sheet', 'progresso_bi', 'progresso_cicd', 'progresso_gov',
                                            'progresso_geo', 'progresso_cloud', 'progresso_ino', 'progresso_chain',
                                            'progresso_ml', 'progresso_dl', 'progresso_bot', 'progresso_ts', 'progresso_hub', 'progresso_arch', 'progresso_app', 'progresso_test', 'progresso_api', 'progresso_mlops', 'progresso_digital', 'progresso_product', 'progresso_ai', 'progresso_ops', 'progresso_price', 'progresso_dev', 'progresso_grid', 'progresso_vec', 'progresso_viz', 'progresso_invest', 'progresso_risk', 'progresso_bio', 'progresso_q', 'progresso_auto', 'progresso_r')),
  chave     text not null check (chave ~ '^[a-zA-Z_]+$'),
  campo_ok  text check (campo_ok ~ '^[a-zA-Z_]+$'),
  minimo    int  not null check (minimo > 0),
  horas     int  check (horas > 0),
  ativo     boolean not null default true
);
-- O check acima só vale na criação da tabela. Para bancos que já têm a tabela, recria o check com a lista atual
-- (a lista é uma trava de segurança: emitir_certificado só lê destas tabelas).
-- Soma a lista conhecida às tabelas já cadastradas: rodar este arquivo nunca derruba a linha de um jogo
-- que o esquema do próprio jogo acrescentou.
do $$
declare lista text;
begin
  select string_agg(quote_literal(t), ', ' order by t) into lista from (
    select unnest(array['progresso', 'progresso_web', 'progresso_sepia', 'progresso_rs', 'progresso_sql', 'progresso_flow',
                        'progresso_sec', 'progresso_net', 'progresso_sh', 'progresso_math', 'progresso_ux', 'progresso_stat',
                        'progresso_alg', 'progresso_sys', 'progresso_money', 'progresso_fin', 'progresso_sheet', 'progresso_bi',
                        'progresso_cicd', 'progresso_gov', 'progresso_geo', 'progresso_cloud', 'progresso_ino', 'progresso_chain',
                        'progresso_ml', 'progresso_dl', 'progresso_bot', 'progresso_ts', 'progresso_hub', 'progresso_arch', 'progresso_app', 'progresso_test', 'progresso_api', 'progresso_mlops', 'progresso_digital', 'progresso_product', 'progresso_ai', 'progresso_ops', 'progresso_price', 'progresso_dev', 'progresso_grid', 'progresso_vec', 'progresso_viz', 'progresso_invest', 'progresso_risk', 'progresso_bio', 'progresso_q', 'progresso_auto', 'progresso_r']) as t
    union select tabela from public.certificado_cursos) x;
  alter table public.certificado_cursos drop constraint if exists certificado_cursos_tabela_check;
  execute format('alter table public.certificado_cursos add constraint certificado_cursos_tabela_check check (tabela in (%s))', lista);
end $$;
alter table public.certificado_cursos enable row level security;
drop policy if exists "ler cursos" on public.certificado_cursos;
create policy "ler cursos" on public.certificado_cursos for select to anon, authenticated using (true);
-- Sem este grant a política acima não basta: o projeto não dá permissão automática às tabelas novas.
grant select on public.certificado_cursos to anon, authenticated;

-- Cursos com certificado hoje. Cada jogo novo acrescenta a sua linha (ver docs/certificados.md).
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo) values
  ('rs',  'HRS', 'Hermit.rs · Rust e engenharia de software', 'Hermit.rs · Rust and software engineering', 'progresso_rs',    'feitas',  null,        77),
  ('lab', 'SPL', 'Sepia.lab · Lógica, dados e IA',            'Sepia.lab · Logic, data and AI',            'progresso_sepia', 'missoes', 'concluida', 20),
  ('web', 'SWB', 'Silk.web · HTML, CSS e JavaScript',         'Silk.web · HTML, CSS and JavaScript',       'progresso_web',   'done',    null,        82),
  ('py',  'CPY', 'Coral.py · Python e dados',                 'Coral.py · Python and data',                'progresso',       'done',    null,        48),
  ('ux',  'MUX', 'Morpho.ux · UI e UX do zero',               'Morpho.ux · UI and UX from scratch',        'progresso_ux',    'missoes', 'concluida', 13),
  ('sql', 'MSQ', 'Mole.sql · Bancos de dados e SQL',          'Mole.sql · Databases and SQL',              'progresso_sql',   'missoes', 'concluida', 19),
  ('math','NMT', 'Nautilus.math · Matemática computacional',  'Nautilus.math · Computational mathematics', 'progresso_math',  'missoes', 'concluida', 21),
  ('stat','FST', 'Finch.stat · Estatística',                  'Finch.stat · Statistics',                   'progresso_stat',  'missoes', 'concluida', 33),
  ('sys', 'BSY', 'Bison.sys · Arquitetura de computadores',   'Bison.sys · Computer architecture',         'progresso_sys',   'missoes', 'concluida', 35),
  ('alg', 'OAL', 'Octopus.alg · Algoritmos e estruturas de dados', 'Octopus.alg · Algorithms and data structures', 'progresso_alg', 'licoes', 'concluida', 60),
  ('money','PMN', 'Penguin.money · Educação financeira',      'Penguin.money · Personal finance',          'progresso_money', 'missoes', 'concluida', 28),
  ('fin', 'FFN', 'Fox.fin · Modelagem financeira',            'Fox.fin · Financial modelling',             'progresso_fin',   'missoes', 'concluida', 40),
  ('sheet','SQS', 'Squirrel.sheet · Planilhas (Excel e Google Planilhas)', 'Squirrel.sheet · Spreadsheets (Excel and Google Sheets)', 'progresso_sheet', 'licoes', 'concluida', 70),
  ('bi',  'OBI', 'Owl.bi · Business Intelligence e modelagem de dados', 'Owl.bi · Business Intelligence and data modeling', 'progresso_bi', 'licoes', 'concluida', 60),
  ('flow','BFL', 'Beaver.flow · Engenharia de dados',         'Beaver.flow · Data engineering',            'progresso_flow',  'missoes', 'concluida', 21),
  ('sec', 'MSC', 'Mantis.sec · Cibersegurança defensiva',   'Mantis.sec · Defensive cybersecurity',      'progresso_sec',   'missoes', 'concluida', 21),
  ('net', 'TNT', 'Tern.net · Redes de computadores',          'Tern.net · Computer networking',            'progresso_net',   'missoes', 'concluida', 21),
  ('cicd', 'TRM', 'Termite.cicd · DevOps e CI/CD',            'Termite.cicd · DevOps and CI/CD',           'progresso_cicd',  'missoes', 'concluida', 27),
  ('gov',  'EGV', 'Elephant.gov · Governança de dados e IA',  'Elephant.gov · Data and AI governance',     'progresso_gov',   'missoes', 'concluida', 37),
  ('geo',  'TGE', 'Turtle.geo · Geoprocessamento com Python', 'Turtle.geo · Geospatial analysis with Python', 'progresso_geo', 'licoes', 'concluida', 50),
  ('cloud', 'FCL', 'Falcon.cloud · Computação em nuvem e sistemas distribuídos', 'Falcon.cloud · Cloud computing and distributed systems', 'progresso_cloud', 'missoes', 'concluida', 25),
  ('ino',  'INO', 'Firefly.ino · Eletrônica e Arduino', 'Firefly.ino · Electronics and Arduino', 'progresso_ino', 'missoes', 'concluida', 36),
  ('chain','CCH', 'Centipede.chain · Blockchain explicada', 'Centipede.chain · Blockchain explained', 'progresso_chain', 'licoes', 'concluida', 50),
  ('ml',   'RML', 'Raccoon.ml · Machine learning com Python', 'Raccoon.ml · Machine learning with Python', 'progresso_ml', 'licoes', 'concluida', 72),
  ('dl',   'AXL', 'Axolotl.dl · Deep learning', 'Axolotl.dl · Deep learning', 'progresso_dl', 'missoes', 'concluida', 35),
  ('bot',  'MKT', 'Meerkat.bot · Aplicações com IA, RAG e agentes', 'Meerkat.bot · AI applications, RAG and agents', 'progresso_bot', 'licoes', 'concluida', 60),
  ('ts',   'ATS', 'Armadillo.ts · TypeScript e React', 'Armadillo.ts · TypeScript and React', 'progresso_ts', 'licoes', 'concluida', 50),
  ('hub',  'WVR', 'Weaver.hub · GitHub para iniciantes', 'Weaver.hub · GitHub for beginners', 'progresso_hub', 'missoes', 'concluida', 41),
  ('arch', 'HRA', 'Heron.arch · Arquitetura de software', 'Heron.arch · Software architecture', 'progresso_arch', 'missoes', 'concluida', 37),
  ('app',  'KOA', 'Koala.app · Desenvolvimento mobile com Flutter e Dart', 'Koala.app · Mobile development with Flutter and Dart', 'progresso_app', 'missoes', 'concluida', 38),
  ('test', 'GKT', 'Gecko.test · Testes e qualidade de software', 'Gecko.test · Software testing and quality', 'progresso_test', 'missoes', 'concluida', 25),
  ('api',  'ANT', 'Ant.api · Back-end e APIs', 'Ant.api · Back-end and APIs', 'progresso_api', 'missoes', 'concluida', 37),
  ('mlops', 'ORC', 'Orca.ml · MLOps e LLMOps', 'Orca.ml · MLOps and LLMOps', 'progresso_mlops', 'missoes', 'concluida', 37),
  ('digital', 'CAP', 'Capybara.digital · Informática básica e vida digital segura', 'Capybara.digital · Basic computer skills and safe digital life', 'progresso_digital', 'missoes', 'concluida', 37),
  ('product', 'CHM', 'Chameleon.product · Gestão de produtos digitais', 'Chameleon.product · Digital product management', 'progresso_product', 'missoes', 'concluida', 37),
  ('ai', 'LNX', 'Lynx.ai · Uso crítico de IA no trabalho', 'Lynx.ai · Critical use of AI at work', 'progresso_ai', 'missoes', 'concluida', 37),
  ('ops', 'OTR', 'Otter.ops · Gestão de projetos e processos', 'Otter.ops · Project and process management', 'progresso_ops', 'missoes', 'concluida', 37),
  ('price', 'BRP', 'Bear.price · Precificação', 'Bear.price · Pricing', 'progresso_price', 'missoes', 'concluida', 31),
  ('dev', 'CLD', 'Collie.dev · Programar com agentes', 'Collie.dev · Coding with agents', 'progresso_dev', 'missoes', 'concluida', 37),
  ('grid', 'EEL', 'Eel.grid · Energia elétrica e redes inteligentes', 'Eel.grid · Electricity and smart grids', 'progresso_grid', 'missoes', 'concluida', 37),
  ('vec', 'STV', 'Starling.vec · Bancos de dados vetoriais', 'Starling.vec · Vector databases', 'progresso_vec', 'missoes', 'concluida', 37),
  ('bio', 'PLT', 'Platypus.bio · Bioinformática e DNA', 'Platypus.bio · Bioinformatics and DNA', 'progresso_bio', 'missoes', 'concluida', 37),
  ('q', 'CTQ', 'Cat.q · Computação quântica', 'Cat.q · Quantum computing', 'progresso_q', 'missoes', 'concluida', 37),
  ('r', 'PCK', 'Peacock.r · Linguagem R e análise de dados', 'Peacock.r · R language and data analysis', 'progresso_r', 'missoes', 'concluida', 37),
  ('auto', 'HNY', 'Honeybee.auto · Automação de processos', 'Honeybee.auto · Process automation', 'progresso_auto', 'missoes', 'concluida', 37),
  ('viz', 'BWB', 'Bowerbird.viz · Visualização de dados sem programar', 'Bowerbird.viz · Data visualization with no coding', 'progresso_viz', 'missoes', 'concluida', 31),
  ('invest', 'SLT', 'Sloth.invest · Investimentos para iniciantes', 'Sloth.invest · Investing for beginners', 'progresso_invest', 'missoes', 'concluida', 37),
  ('risk', 'HDG', 'Hedgehog.risk · Riscos, seguros e golpes', 'Hedgehog.risk · Risk, insurance and scams', 'progresso_risk', 'missoes', 'concluida', 31)
on conflict (jogo) do update set sigla = excluded.sigla, curso_pt = excluded.curso_pt, curso_en = excluded.curso_en,
  tabela = excluded.tabela, chave = excluded.chave, campo_ok = excluded.campo_ok,
  -- rodar de novo nunca rebaixa o mínimo que o esquema do próprio jogo já subiu
  minimo = greatest(public.certificado_cursos.minimo, excluded.minimo);

-- ---------- Certificados emitidos ----------
create table if not exists public.certificados (
  codigo     text primary key check (codigo ~ '^CF-[A-Z]{2,4}-[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}$'),
  user_id    uuid not null references auth.users(id) on delete cascade,
  jogo       text not null references public.certificado_cursos(jogo),
  nome       text not null check (char_length(nome) between 2 and 80),
  emitido_em timestamptz not null default now(),
  atualizado timestamptz not null default now(),
  unique (user_id, jogo)
);
create index if not exists certificados_codigo_sem_traco on public.certificados (replace(codigo, '-', ''));
alter table public.certificados enable row level security;
drop policy if exists "ler os proprios certificados" on public.certificados;
create policy "ler os proprios certificados" on public.certificados for select to authenticated using (auth.uid() = user_id);
-- Leitura dos próprios certificados (tela "meus certificados", usada pelo Morpho.ux).
grant select on public.certificados to authenticated;

-- ---------- Código: CF-SIGLA-XXXX-XXXX (alfabeto sem I, L, O, U para não confundir) ----------
create or replace function public._codigo_certificado(p_sigla text)
returns text language plpgsql volatile set search_path = '' as $$
declare
  alfa constant text := '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
  b bytea := decode(replace(gen_random_uuid()::text, '-', ''), 'hex');
  s text := '';
  i int;
begin
  for i in 0..7 loop
    s := s || substr(alfa, (get_byte(b, i) % 32) + 1, 1);
  end loop;
  return 'CF-' || p_sigla || '-' || substr(s, 1, 4) || '-' || substr(s, 5, 4);
end $$;
revoke all on function public._codigo_certificado(text) from public, anon, authenticated;

-- ---------- Emitir (só quem está logado e concluiu) ----------
create or replace function public.emitir_certificado(p_jogo text, p_nome text)
returns json language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  c public.certificado_cursos;
  nome_limpo text := btrim(regexp_replace(coalesce(p_nome, ''), '\s+', ' ', 'g'));
  feitos int := 0;
  cert public.certificados;
  tentativa int := 0;
begin
  if uid is null then
    raise exception 'precisa_entrar' using hint = 'Entre com a conta Code Fauna para emitir o certificado.';
  end if;
  select * into c from public.certificado_cursos where jogo = p_jogo and ativo;
  if not found then
    raise exception 'curso_sem_certificado';
  end if;
  if char_length(nome_limpo) < 2 or char_length(nome_limpo) > 80 then
    raise exception 'nome_invalido' using hint = 'O nome precisa ter entre 2 e 80 caracteres.';
  end if;

  -- Conta os itens concluídos no progresso salvo na conta (nunca no que o navegador mandar agora).
  execute format(
    'select count(*) from public.%I p, jsonb_each(coalesce(p.dados -> %L, ''{}''::jsonb)) e
      where p.user_id = $1 and jsonb_typeof(p.dados -> %L) = ''object'' %s',
    c.tabela, c.chave, c.chave,
    case when c.campo_ok is null then '' else format('and (e.value ->> %L)::boolean is true', c.campo_ok) end)
  into feitos using uid;

  if feitos < c.minimo then
    raise exception 'curso_incompleto' using detail = json_build_object('feitos', feitos, 'minimo', c.minimo)::text;
  end if;

  select * into cert from public.certificados where user_id = uid and jogo = c.jogo;
  if found then
    if cert.nome is distinct from nome_limpo then
      update public.certificados set nome = nome_limpo, atualizado = now() where codigo = cert.codigo returning * into cert;
    end if;
  else
    loop
      tentativa := tentativa + 1;
      begin
        insert into public.certificados (codigo, user_id, jogo, nome)
        values (public._codigo_certificado(c.sigla), uid, c.jogo, nome_limpo) returning * into cert;
        exit;
      exception when unique_violation then
        -- Corrida: outra aba já emitiu para esta conta e curso.
        select * into cert from public.certificados where user_id = uid and jogo = c.jogo;
        if found then exit; end if;
        if tentativa >= 5 then raise; end if; -- colisão de código (rara): tenta outro
      end;
    end loop;
  end if;

  return json_build_object('codigo', cert.codigo, 'nome', cert.nome, 'jogo', cert.jogo,
    'curso_pt', c.curso_pt, 'curso_en', c.curso_en, 'emitido_em', cert.emitido_em,
    'url', 'https://yucavalcante.com/code-fauna/validar/?c=' || cert.codigo);
end $$;
revoke all on function public.emitir_certificado(text, text) from public, anon;
grant execute on function public.emitir_certificado(text, text) to authenticated;

-- ---------- Validar (público, por código; mostra só nome, curso e data) ----------
create or replace function public.validar_certificado(p_codigo text)
returns json language sql stable security definer set search_path = '' as $$
  with alvo as (
    select upper(regexp_replace(coalesce(p_codigo, ''), '[^0-9A-Za-z]', '', 'g')) as k
  )
  select json_build_object('valido', true, 'codigo', ce.codigo, 'nome', ce.nome, 'jogo', ce.jogo,
           'curso_pt', cu.curso_pt, 'curso_en', cu.curso_en, 'emitido_em', ce.emitido_em)
    from public.certificados ce
    join public.certificado_cursos cu on cu.jogo = ce.jogo, alvo
   where replace(ce.codigo, '-', '') = alvo.k
     and char_length(alvo.k) between 12 and 14
   limit 1
$$;
revoke all on function public.validar_certificado(text) from public;
grant execute on function public.validar_certificado(text) to anon, authenticated;
