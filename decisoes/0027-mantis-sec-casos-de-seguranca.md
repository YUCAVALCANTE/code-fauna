# 0027 · Mantis.sec jogável, com os casos de segurança da coleção como prática

- **Data:** 22/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 22/12/2026, para começar o Mantis.sec e perguntou se valia levar para dentro dele o trabalho de segurança feito na coleção)
- **Produtos afetados:** Mantis.sec (repositório mantis-sec), certificado MSC e carga horária no hub

## Situação anterior

O Mantis.sec tinha só o site com a ementa (10 mundos em 4 atos) e aparecia como "Ementa no ar". Em paralelo, a coleção passou por um trabalho de segurança (dezembro de 2026): varredura de segredos no histórico, proteção contra envio de segredos, Dependabot, regras por linha (RLS) no banco, CSP em todas as páginas, conferência de XSS e menos formas de login.

## Decisão

1. **O Mantis.sec vira jogo completo**, com os 10 mundos do GDD (2 missões cada, 20 no total) e o projeto final "Plano de defesa da Trilha Lúmen" (rubrica de 100 pontos, aprovação com 80 e sem erro crítico). O endereço `/mantis-sec/` abre o jogo; a ementa vai para `/mantis-sec/ementa/`, com o mesmo visual.
2. **Os casos da coleção entram como prática, sem mudar o escopo do GDD.** Cada caso fica no mundo que já trata do assunto:
   - chave secreta no repositório e proteção de envio → 03 Keys e 05 Signals;
   - menos formas de login e endereços de retorno permitidos → 02 Identity;
   - regras por linha (RLS) → 04 Trust;
   - CSP e XSS (`textContent` em vez de `innerHTML`) e Dependabot → 07 Shields;
   - métricas sem dado pessoal → 08 Privacy;
   - checagem diária com novas tentativas antes de acusar → 05 Signals.
3. **Tudo fictício.** Os casos são recontados na escola Trilha Lúmen e na clínica Vila Sol, com domínios `.exemplo` e chaves falsas curtas (`pub_demo_…`, `sec_demo_••••`). Nenhum endereço, configuração ou limite do banco real da coleção aparece no jogo. O gerador de conteúdo do mantis-sec recusa qualquer texto com padrão de chave real ou de endereço de banco.
4. **Certificado MSC** exige 21 itens (20 missões + projeto final), e a **carga horária é de 7 horas** (20 missões de cerca de 18 minutos e o projeto final).

## Consequências

- O `supabase/esquema.sql` do mantis-sec (tabela `progresso_sec`, RLS e linha do certificado) precisa ser rodado no Supabase. A linha `sec` também entrou em `supabase/certificados.sql`.
- O pôster do hub passa de "Ver ementa" para "Jogar".
- Quando a coleção ganhar uma prática de segurança nova, ela pode virar caso do Mantis.sec, no mundo que já trata do assunto, sem criar mundo novo.
