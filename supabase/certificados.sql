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
                                            'progresso_ml', 'progresso_dl', 'progresso_bot', 'progresso_ts', 'progresso_hub', 'progresso_arch', 'progresso_app', 'progresso_test', 'progresso_api', 'progresso_mlops', 'progresso_digital', 'progresso_product', 'progresso_ai', 'progresso_ops', 'progresso_price', 'progresso_dev', 'progresso_grid', 'progresso_vec', 'progresso_viz', 'progresso_invest', 'progresso_risk', 'progresso_bio', 'progresso_q', 'progresso_auto', 'progresso_r', 'progresso_nlp', 'progresso_copy', 'progresso_rec', 'progresso_nosql', 'progresso_rl', 'progresso_a11y', 'progresso_cast')),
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
                        'progresso_ml', 'progresso_dl', 'progresso_bot', 'progresso_ts', 'progresso_hub', 'progresso_arch', 'progresso_app', 'progresso_test', 'progresso_api', 'progresso_mlops', 'progresso_digital', 'progresso_product', 'progresso_ai', 'progresso_ops', 'progresso_price', 'progresso_dev', 'progresso_grid', 'progresso_vec', 'progresso_viz', 'progresso_invest', 'progresso_risk', 'progresso_bio', 'progresso_q', 'progresso_auto', 'progresso_r', 'progresso_nlp', 'progresso_copy', 'progresso_rec', 'progresso_nosql', 'progresso_rl', 'progresso_a11y', 'progresso_cast']) as t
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
  ('rl', 'RAT', 'Rat.rl · Aprendizado por reforço', 'Rat.rl · Reinforcement learning', 'progresso_rl', 'missoes', 'concluida', 37),
  ('a11y', 'BAT', 'Bat.a11y · Acessibilidade digital', 'Bat.a11y · Digital accessibility', 'progresso_a11y', 'missoes', 'concluida', 37),
  ('ops', 'OTR', 'Otter.ops · Gestão de projetos e processos', 'Otter.ops · Project and process management', 'progresso_ops', 'missoes', 'concluida', 37),
  ('price', 'BRP', 'Bear.price · Precificação', 'Bear.price · Pricing', 'progresso_price', 'missoes', 'concluida', 31),
  ('dev', 'CLD', 'Collie.dev · Programar com agentes', 'Collie.dev · Coding with agents', 'progresso_dev', 'missoes', 'concluida', 37),
  ('grid', 'EEL', 'Eel.grid · Energia elétrica e redes inteligentes', 'Eel.grid · Electricity and smart grids', 'progresso_grid', 'missoes', 'concluida', 37),
  ('vec', 'STV', 'Starling.vec · Bancos de dados vetoriais', 'Starling.vec · Vector databases', 'progresso_vec', 'missoes', 'concluida', 37),
  ('bio', 'PLT', 'Platypus.bio · Bioinformática e DNA', 'Platypus.bio · Bioinformatics and DNA', 'progresso_bio', 'missoes', 'concluida', 37),
  ('q', 'CTQ', 'Cat.q · Computação quântica', 'Cat.q · Quantum computing', 'progresso_q', 'missoes', 'concluida', 37),
  ('r', 'PCK', 'Peacock.r · Linguagem R e análise de dados', 'Peacock.r · R language and data analysis', 'progresso_r', 'missoes', 'concluida', 37),
  ('nosql', 'PNG', 'Pangolin.db · Bancos de dados NoSQL', 'Pangolin.db · NoSQL databases', 'progresso_nosql', 'missoes', 'concluida', 38),
  ('cast', 'GRH', 'Groundhog.cast · Previsão de séries temporais', 'Groundhog.cast · Time series forecasting', 'progresso_cast', 'missoes', 'concluida', 37),
  ('nlp', 'LYR', 'Lyrebird.nlp · Processamento de linguagem natural', 'Lyrebird.nlp · Natural language processing', 'progresso_nlp', 'missoes', 'concluida', 37),
  ('copy', 'PRT', 'Parrot.copy · UX writing', 'Parrot.copy · UX writing', 'progresso_copy', 'missoes', 'concluida', 31),
  ('rec', 'MGP', 'Magpie.rec · Sistemas de recomendação', 'Magpie.rec · Recommender systems', 'progresso_rec', 'missoes', 'concluida', 37),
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

-- >>> TEMPO MÍNIMO (decisão 0055). O trecho entre os marcadores é também o script avulso para bancos que já têm
-- >>> os certificados: ferramentas/script_tempo_minimo.py o copia para um arquivo só.
-- ---------- Tempo mínimo de cada curso, contado pelo relógio do servidor ----------
-- O progresso é gravado pelo navegador, então dá para forjá-lo. O que o navegador não controla é a hora do servidor:
-- na primeira vez que uma conta grava progresso num jogo, um gatilho anota a hora em certificado_relogio. O certificado
-- só sai depois de minutos_minimos desde essa hora. São minutos corridos, com ou sem o jogo aberto.
-- Regra dos valores: um quarto da carga horária (js/certificado.js), em minutos. Curso novo sem valor próprio: 2 horas.
alter table public.certificado_cursos add column if not exists minutos_minimos int not null default 120;
alter table public.certificado_cursos drop constraint if exists certificado_cursos_minutos_check;
alter table public.certificado_cursos add constraint certificado_cursos_minutos_check check (minutos_minimos between 0 and 1440);
update public.certificado_cursos c set minutos_minimos = v.minutos
from (values
  ('py', 180), ('web', 315), ('lab', 45), ('rs', 150), ('ux', 45), ('sql', 120), ('math', 180), ('stat', 180),
  ('sys', 270), ('alg', 240), ('money', 240), ('fin', 225), ('sheet', 240), ('bi', 150), ('sh', 150), ('flow', 75),
  ('sec', 105), ('net', 120), ('cicd', 150), ('chain', 90), ('gov', 120), ('geo', 165), ('cloud', 135), ('ino', 150),
  ('ml', 210), ('dl', 105), ('bot', 210), ('ts', 195), ('hub', 180), ('arch', 195), ('app', 330), ('test', 135),
  ('api', 300), ('mlops', 225), ('digital', 180), ('product', 240), ('ai', 240), ('ops', 270), ('price', 225), ('dev', 210),
  ('grid', 240), ('vec', 240), ('viz', 210), ('invest', 240), ('risk', 210), ('bio', 240), ('q', 240), ('r', 240),
  ('auto', 210), ('nlp', 240), ('copy', 210), ('rec', 240), ('nosql', 240), ('rl', 240), ('a11y', 240), ('cast', 240)
) as v(jogo, minutos) where v.jogo = c.jogo;

-- Uma linha por conta e por tabela de progresso. Ninguém grava aqui pelo navegador: só o gatilho e emitir_certificado.
-- Apagar o progresso não zera o relógio; apagar a conta apaga a linha.
create table if not exists public.certificado_relogio (
  user_id uuid not null references auth.users(id) on delete cascade,
  tabela  text not null,
  inicio  timestamptz not null default now(),
  primary key (user_id, tabela)
);
alter table public.certificado_relogio enable row level security;
revoke all on public.certificado_relogio from anon, authenticated;
drop policy if exists "ler o proprio relogio" on public.certificado_relogio;
create policy "ler o proprio relogio" on public.certificado_relogio for select to authenticated using (auth.uid() = user_id);
grant select on public.certificado_relogio to authenticated;

-- Quantos itens do curso estão concluídos num progresso.
create or replace function public._itens_feitos(p_dados jsonb, p_chave text, p_campo_ok text)
returns int language sql immutable set search_path = '' as $$
  select count(*)::int
    from jsonb_each(case when jsonb_typeof(p_dados -> p_chave) = 'object' then p_dados -> p_chave else '{}'::jsonb end) e
   where p_campo_ok is null or lower(e.value ->> p_campo_ok) in ('true', '1')
$$;
revoke all on function public._itens_feitos(jsonb, text, text) from public, anon, authenticated;

-- Quem jogou antes de 2027: até 31/12/2026 dava para fazer o curso inteiro sem conta, e o progresso do aparelho sobe de
-- uma vez quando a pessoa entra. Esta função acha o primeiro dia de estudo de dezembro de 2026 registrado no progresso
-- (data das missões, dias de estudo ou último dia), ou nulo se não houver.
create or replace function public._estudo_antes_de_2027(p_dados jsonb)
returns timestamptz language sql immutable set search_path = '' as $$
  with d as (select case when jsonb_typeof(p_dados) = 'object' then p_dados else '{}'::jsonb end as j),
  textos as (
    select e.value ->> 'concluidaEm' as x from d, unnest(array['missoes', 'licoes']) k,
      jsonb_each(case when jsonb_typeof(j -> k) = 'object' then j -> k else '{}'::jsonb end) e
    union all select e.value from d, jsonb_each_text(case when jsonb_typeof(j -> 'quando') = 'object' then j -> 'quando' else '{}'::jsonb end) e
    union all select e.value from d, jsonb_array_elements_text(case when jsonb_typeof(j -> 'dias') = 'array' then j -> 'dias' else '[]'::jsonb end) e
    union all select e.key from d, jsonb_each(case when jsonb_typeof(j -> 'dias') = 'object' then j -> 'dias' else '{}'::jsonb end) e
    union all select j ->> 'last' from d
  ),
  horas as (
    select case
      when x ~ '^[0-9]{13}(\.[0-9]+)?$' then to_timestamp(x::numeric / 1000)                            -- milissegundos
      when x ~ '^[0-9]{5}$' then to_timestamp(x::numeric * 86400)                                       -- dias desde 1970
      when x ~ '^2026-12-(0?[1-9]|[12][0-9]|3[01])$' then timestamptz '2026-12-01 00:00+00' + (split_part(x, '-', 3)::int - 1) * interval '1 day'
    end as t from textos
  )
  select min(t) from horas where t >= timestamptz '2026-12-09 00:00+00' and t < timestamptz '2027-01-01 00:00+00'
$$;
revoke all on function public._estudo_antes_de_2027(jsonb) from public, anon, authenticated;

-- Hora em que o relógio começa para um progresso que chega agora: a do servidor. Até 31/03/2027, quem traz estudo de
-- antes de 2027 começa no dia desse estudo. Essas datas vêm do navegador, por isso a tolerância tem prazo para acabar.
create or replace function public._inicio_do_relogio(p_dados jsonb)
returns timestamptz language sql stable set search_path = '' as $$
  select case when now() < timestamptz '2027-04-01 03:00+00'
    then least(now(), coalesce(public._estudo_antes_de_2027(p_dados), now())) else now() end
$$;
revoke all on function public._inicio_do_relogio(jsonb) from public, anon, authenticated;

create or replace function public._marcar_relogio()
returns trigger language plpgsql security definer set search_path = '' as $$
begin
  -- Enquanto vale a tolerância, olha também as gravações seguintes: o aparelho com o estudo antigo pode entrar depois.
  if now() < timestamptz '2027-04-01 03:00+00'
     or not exists (select from public.certificado_relogio r where r.user_id = new.user_id and r.tabela = tg_table_name) then
    insert into public.certificado_relogio as r (user_id, tabela, inicio)
    values (new.user_id, tg_table_name, public._inicio_do_relogio(new.dados))
    on conflict (user_id, tabela) do update set inicio = excluded.inicio where excluded.inicio < r.inicio;
  end if;
  return null;
exception when others then
  return null; -- o relógio nunca pode impedir alguém de salvar o progresso
end $$;
revoke all on function public._marcar_relogio() from public, anon, authenticated;

-- Liga o gatilho na tabela de um curso. Curso novo ganha o relógio sozinho, ao entrar em certificado_cursos.
create or replace function public._ligar_relogio()
returns trigger language plpgsql set search_path = '' as $$
begin
  if to_regclass('public.' || quote_ident(new.tabela)) is not null then
    execute format('create or replace trigger certificado_relogio after insert or update on public.%I
                    for each row execute function public._marcar_relogio()', new.tabela);
  end if;
  return null;
end $$;
revoke all on function public._ligar_relogio() from public, anon, authenticated;
create or replace trigger ligar_relogio after insert or update of tabela on public.certificado_cursos
  for each row execute function public._ligar_relogio();
update public.certificado_cursos set tabela = tabela; -- liga nos cursos que já existem

-- Quem já tem progresso na conta quando a regra entra: curso completo não espera nada; curso pela metade conta desde a
-- criação da conta ou desde o primeiro estudo registrado, o que vier antes.
do $$
declare c record;
begin
  for c in select * from public.certificado_cursos where to_regclass('public.' || quote_ident(tabela)) is not null loop
    execute format(
      'insert into public.certificado_relogio (user_id, tabela, inicio)
       select p.user_id, %L, case when public._itens_feitos(p.dados, %L, %L) >= %s then timestamptz ''2026-12-09 00:00+00''
                                  else least(now(), u.created_at, public._estudo_antes_de_2027(p.dados)) end
         from public.%I p join auth.users u on u.id = p.user_id
       on conflict do nothing', c.tabela, c.chave, c.campo_ok, c.minimo, c.tabela);
  end loop;
end $$;

-- ---------- Prova curta, sorteada e corrigida no servidor (decisão 0056) ----------
-- As perguntas ficam só no banco: nem o repositório nem o navegador têm o gabarito. O navegador recebe o enunciado e as
-- opções embaralhadas e manda de volta as escolhas. Curso com prova_minimo = 0 não tem prova.
alter table public.certificado_cursos add column if not exists prova_minimo int not null default 0;
alter table public.certificado_cursos drop constraint if exists certificado_cursos_prova_check;
alter table public.certificado_cursos add constraint certificado_cursos_prova_check check (prova_minimo between 0 and 10);

-- grupo: assunto de 1 a 10. A prova sorteia uma pergunta de cada grupo.
-- dados: { tema, pergunta: {pt, en}, codigo ou null, opcoes: [{pt, en} x 4], certa: posição da opção certa, contando do zero }
create table if not exists public.certificado_perguntas (
  id    text primary key,
  jogo  text not null references public.certificado_cursos(jogo),
  grupo int  not null check (grupo between 1 and 10),
  dados jsonb not null,
  ativa boolean not null default true
);
alter table public.certificado_perguntas enable row level security;
revoke all on public.certificado_perguntas from anon, authenticated;
drop policy if exists "ninguem le as perguntas" on public.certificado_perguntas;
create policy "ninguem le as perguntas" on public.certificado_perguntas for select to authenticated using (false);

-- perguntas: [{ id, ordem: [posições das opções na ordem em que apareceram], dados: cópia da pergunta }]. A cópia, feita no
-- sorteio, permite editar ou apagar uma pergunta sem estragar as provas abertas; como ela tem o gabarito, ninguém lê a tabela.
-- minimo: os acertos exigidos quando a prova foi sorteada.
create table if not exists public.certificado_provas (
  id         uuid primary key default gen_random_uuid(),
  user_id    uuid not null references auth.users(id) on delete cascade,
  jogo       text not null references public.certificado_cursos(jogo),
  perguntas  jsonb not null,
  minimo     int not null check (minimo between 1 and 10),
  criada_em  timestamptz not null default now(),
  enviada_em timestamptz,
  acertos    int,
  aprovada   boolean not null default false,
  rever      jsonb
);
create index if not exists certificado_provas_da_pessoa on public.certificado_provas (user_id, jogo, criada_em desc);
alter table public.certificado_provas enable row level security;
revoke all on public.certificado_provas from anon, authenticated;
drop policy if exists "ninguem le as provas" on public.certificado_provas;
create policy "ninguem le as provas" on public.certificado_provas for select to authenticated using (false);

-- Curso completo e tempo mínimo: a mesma conferência para começar a prova e para emitir. Dá erro se faltar algo.
create or replace function public._conferir_curso(p_uid uuid, c public.certificado_cursos)
returns void language plpgsql set search_path = '' as $$
declare
  feitos int := 0;
  comeco timestamptz;
  libera timestamptz;
begin
  -- Conta os itens concluídos no progresso salvo na conta (nunca no que o navegador mandar agora).
  execute format('select public._itens_feitos(p.dados, $2, $3) from public.%I p where p.user_id = $1', c.tabela)
    into feitos using p_uid, c.chave, c.campo_ok;
  feitos := coalesce(feitos, 0);
  if feitos < c.minimo then
    raise exception 'curso_incompleto' using detail = json_build_object('feitos', feitos, 'minimo', c.minimo)::text;
  end if;

  -- Tempo mínimo desde a primeira gravação nesta conta, pela hora do servidor.
  select r.inicio into comeco from public.certificado_relogio r where r.user_id = p_uid and r.tabela = c.tabela;
  libera := comeco + make_interval(mins => c.minutos_minimos);
  if comeco is null or now() < libera then
    raise exception 'tempo_minimo' using detail = json_build_object(
      'minutos', c.minutos_minimos,
      'falta_segundos', ceil(extract(epoch from coalesce(libera - now(), make_interval(mins => c.minutos_minimos))))::int)::text;
  end if;
end $$;
revoke all on function public._conferir_curso(uuid, public.certificado_cursos) from public, anon, authenticated;

-- Uma prova como o navegador a vê: sem dizer qual opção é a certa.
create or replace function public._prova_aberta(p public.certificado_provas)
returns json language sql stable set search_path = '' as $$
  select json_build_object('prova', p.id, 'minimo', p.minimo, 'total', jsonb_array_length(p.perguntas), 'perguntas', json_agg(
           json_build_object('codigo', s.item -> 'dados' ->> 'codigo', 'pergunta', s.item -> 'dados' -> 'pergunta',
             'opcoes', (select json_agg(s.item -> 'dados' -> 'opcoes' -> o.i::int order by o.n) from jsonb_array_elements_text(s.item -> 'ordem') with ordinality o(i, n)))
           order by s.n))
    from jsonb_array_elements(p.perguntas) with ordinality s(item, n)
$$;
revoke all on function public._prova_aberta(public.certificado_provas) from public, anon, authenticated;

-- Espera depois de uma prova sem aprovação: 1 hora na primeira vez, 4 na segunda e 24 daí em diante. Sem isso, repetir a
-- prova muitas vezes no mesmo dia revelaria as respostas aos poucos.
create or replace function public._prova_libera(p public.certificado_provas)
returns timestamptz language sql stable set search_path = '' as $$
  select p.enviada_em + case count(*) when 0 then interval '1 hour' when 1 then interval '4 hours' else interval '24 hours' end
    from public.certificado_provas a
   where a.user_id = p.user_id and a.jogo = p.jogo and a.enviada_em < p.enviada_em
$$;
revoke all on function public._prova_libera(public.certificado_provas) from public, anon, authenticated;

-- O resultado como o navegador o vê: nota, assuntos a rever e quando abre a próxima. Nunca as respostas certas.
create or replace function public._prova_resultado(p public.certificado_provas)
returns json language sql stable set search_path = '' as $$
  select json_build_object('aprovada', p.aprovada, 'acertos', p.acertos, 'total', jsonb_array_length(p.perguntas), 'minimo', p.minimo, 'rever', p.rever,
    'espera_segundos', case when p.aprovada then 0 else greatest(0, ceil(extract(epoch from public._prova_libera(p) - now())))::int end)
$$;
revoke all on function public._prova_resultado(public.certificado_provas) from public, anon, authenticated;

-- Em que ponto a pessoa está: { minimo, aberta: há prova começada, espera: o último resultado, se a próxima ainda não abriu }.
create or replace function public._prova_estado(p_uid uuid, c public.certificado_cursos)
returns json language plpgsql stable set search_path = '' as $$
declare ultima public.certificado_provas;
begin
  select * into ultima from public.certificado_provas where user_id = p_uid and jogo = c.jogo order by criada_em desc limit 1;
  return json_build_object('minimo', case when ultima.enviada_em is null and ultima.criada_em > now() - interval '24 hours' then ultima.minimo else c.prova_minimo end,
    'aberta', coalesce(ultima.enviada_em is null and ultima.criada_em > now() - interval '24 hours', false),
    'espera', case when ultima.enviada_em is not null and public._prova_libera(ultima) > now() then public._prova_resultado(ultima) end);
end $$;
revoke all on function public._prova_estado(uuid, public.certificado_cursos) from public, anon, authenticated;

-- Começar: devolve a prova aberta, se houver uma das últimas 24 horas (recarregar a página não troca as perguntas), ou
-- sorteia outra. Depois de uma prova sem aprovação, a próxima só abre passada a espera (_prova_libera).
create or replace function public.comecar_prova(p_jogo text)
returns json language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  c public.certificado_cursos;
  ultima public.certificado_provas;
  sorteio jsonb;
begin
  if uid is null then raise exception 'precisa_entrar'; end if;
  select * into c from public.certificado_cursos where jogo = p_jogo and ativo and prova_minimo > 0;
  if not found then raise exception 'curso_sem_prova'; end if;
  perform public._conferir_curso(uid, c);
  perform pg_advisory_xact_lock(hashtextextended(uid::text || c.jogo, 0)); -- duas abas não abrem duas provas

  if exists (select from public.certificado_provas where user_id = uid and jogo = c.jogo and aprovada) then
    return json_build_object('aprovada', true);
  end if;
  select * into ultima from public.certificado_provas where user_id = uid and jogo = c.jogo order by criada_em desc limit 1;
  if ultima.enviada_em is null and ultima.criada_em > now() - interval '24 hours' then
    return public._prova_aberta(ultima);
  end if;
  if ultima.enviada_em is not null and public._prova_libera(ultima) > now() then
    raise exception 'prova_espera' using detail = public._prova_resultado(ultima)::text;
  end if;

  -- Uma pergunta por grupo, evitando as da prova anterior, com as opções embaralhadas.
  select jsonb_agg(jsonb_build_object('id', s.id, 'dados', s.dados, 'ordem', (
           select jsonb_agg(i order by random()) from generate_series(0, jsonb_array_length(s.dados -> 'opcoes') - 1) i
            where s.id is not null)) order by s.grupo)
    into sorteio
    from (select distinct on (q.grupo) q.id, q.grupo, q.dados from public.certificado_perguntas q
           where q.jogo = c.jogo and q.ativa
           order by q.grupo, coalesce(ultima.perguntas @> jsonb_build_array(jsonb_build_object('id', q.id)), false), random()) s;
  if coalesce(jsonb_array_length(sorteio), 0) < 10 then raise exception 'curso_sem_prova'; end if;
  insert into public.certificado_provas (user_id, jogo, perguntas, minimo) values (uid, c.jogo, sorteio, c.prova_minimo) returning * into ultima;
  return public._prova_aberta(ultima);
end $$;
revoke all on function public.comecar_prova(text) from public, anon;
grant execute on function public.comecar_prova(text) to authenticated;

-- Entregar: corrige uma vez só. Devolve o número de acertos e os assuntos a rever, nunca as respostas certas.
create or replace function public.entregar_prova(p_prova uuid, p_respostas int[])
returns json language plpgsql security definer set search_path = '' as $$
declare
  p public.certificado_provas;
begin
  select * into p from public.certificado_provas where id = p_prova and user_id = auth.uid() for update;
  if not found then raise exception 'prova_nao_encontrada'; end if;
  if p.enviada_em is null then
    if p.criada_em <= now() - interval '24 hours' then raise exception 'prova_vencida'; end if;
    if cardinality(p_respostas) is distinct from jsonb_array_length(p.perguntas) then raise exception 'prova_incompleta'; end if;
    select count(*) filter (where certo), coalesce(jsonb_agg(tema order by n) filter (where not certo), '[]'::jsonb)
      into p.acertos, p.rever
      from (select s.n, s.item -> 'dados' -> 'tema' as tema,
              coalesce((s.item -> 'ordem' ->> p_respostas[s.n::int])::int = (s.item -> 'dados' ->> 'certa')::int and p_respostas[s.n::int] >= 0, false) as certo
              from jsonb_array_elements(p.perguntas) with ordinality s(item, n)) x;
    p.aprovada := p.acertos >= p.minimo;
    update public.certificado_provas set enviada_em = now(), acertos = p.acertos, aprovada = p.aprovada, rever = p.rever where id = p.id;
    p.enviada_em := now();
  end if;
  return public._prova_resultado(p);
end $$;
revoke all on function public.entregar_prova(uuid, int[]) from public, anon;
grant execute on function public.entregar_prova(uuid, int[]) to authenticated;

-- O nome do certificado pode ser corrigido duas vezes, até 7 dias depois da emissão. Depois disso, fica o que está.
alter table public.certificados add column if not exists trocas_de_nome int not null default 0;

-- ---------- Emitir (só quem está logado, concluiu, cumpriu o tempo mínimo e passou na prova, se o curso tiver) ----------
create or replace function public.emitir_certificado(p_jogo text, p_nome text)
returns json language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  c public.certificado_cursos;
  nome_limpo text := btrim(regexp_replace(coalesce(p_nome, ''), '\s+', ' ', 'g'));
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

  -- Quem já tem o certificado não passa pelas conferências de novo: recebe o mesmo código, com o nome corrigido se ainda puder.
  select * into cert from public.certificados where user_id = uid and jogo = c.jogo;
  if found then
    if cert.nome is distinct from nome_limpo and cert.emitido_em > now() - interval '7 days' then
      update public.certificados set nome = nome_limpo, atualizado = now(), trocas_de_nome = trocas_de_nome + 1
       where codigo = cert.codigo and trocas_de_nome < 2 and nome is distinct from nome_limpo;
      select * into cert from public.certificados where codigo = cert.codigo;
    end if;
  else
    perform public._conferir_curso(uid, c);
    if c.prova_minimo > 0 and not exists (select from public.certificado_provas where user_id = uid and jogo = c.jogo and aprovada) then
      raise exception 'prova_pendente' using detail = public._prova_estado(uid, c)::text;
    end if;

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
    'curso_pt', c.curso_pt, 'curso_en', c.curso_en, 'emitido_em', cert.emitido_em, 'nome_mantido', cert.nome is distinct from nome_limpo,
    'url', 'https://yucavalcante.com/code-fauna/validar/?c=' || cert.codigo);
end $$;
revoke all on function public.emitir_certificado(text, text) from public, anon;
grant execute on function public.emitir_certificado(text, text) to authenticated;
-- <<< TEMPO MÍNIMO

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
