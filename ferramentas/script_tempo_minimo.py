#!/usr/bin/env python3
"""Gera o script avulso do tempo mínimo e da prova do certificado (decisões 0055 e 0056), para colar no SQL Editor do Supabase.

Copia o trecho entre os marcadores de supabase/certificados.sql, para existir uma fonte só.
Uso: python3 ferramentas/script_tempo_minimo.py > code-fauna-certificado.sql
As perguntas da prova não ficam no repositório: entram num script à parte, que também liga a prova do curso.
Antes, confere que os minutos de cada curso são um quarto da carga horária de js/certificado.js.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sql = (RAIZ / 'supabase/certificados.sql').read_text(encoding='utf-8')
js = (RAIZ / 'js/certificado.js').read_text(encoding='utf-8')
trecho = sql[sql.index('-- >>> TEMPO'):sql.index('-- <<< TEMPO')]

carga = {j: int(h) * 15 for j, h in re.findall(r'(\w+): (\d+)', re.search(r'var CARGA = \{(.*?)\}', js).group(1))}
minutos = {j: int(m) for j, m in re.findall(r"\('(\w+)', (\d+)\)", trecho[trecho.index('from (values'):trecho.index('as v(jogo')])}
if carga != minutos:
    sys.exit(f'Minutos diferentes de um quarto da carga horária: {sorted(set(carga.items()) ^ set(minutos.items()))}')

print(f"""-- =====================================================================
-- Code Fauna · Tempo mínimo e prova do certificado
-- Cole tudo no SQL Editor do Supabase e clique em Run. Pode rodar mais de uma vez.
-- Não apaga progresso nem certificado. Precisa dos certificados já instalados.
-- =====================================================================
begin;
{trecho}
commit;

-- Conferência: cursos = {len(carga)}, com_relogio = {len(carga)}, sem_tempo = 0
select (select count(*) from public.certificado_cursos) as cursos,
       (select count(distinct tgrelid) from pg_trigger where tgname = 'certificado_relogio') as com_relogio,
       (select count(*) from public.certificado_cursos where minutos_minimos = 0) as sem_tempo,
       (select count(*) from public.certificados) as certificados_mantidos,
       (select count(*) from public.certificado_relogio) as contas_e_jogos_ja_contados;""")
