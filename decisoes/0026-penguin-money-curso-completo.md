# 0026 · Penguin.money completo: 14 mundos, desafios dos atos e projeto final

- **Data:** 22/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 22/12/2026, a trilha 100% completa)
- **Produtos afetados:** Penguin.money (repositório penguin-money), certificado PMN e carga horária no hub

## Situação anterior

O Penguin.money estava no ar desde 13/12/2026 como MVP: mundos 01 a 04 (Budget, Goals, Interest e Credit), 8 missões, certificado com mínimo de 8 missões e carga de 4 horas (decisão 0016). Os mundos 05 a 14 apareciam como "Em breve".

## Decisão

1. **Os 14 mundos do GDD estão jogáveis**, com 2 missões cada (28 no total), em português e inglês. A ordem segue a da decisão 0016 (Credit no 04, Inflation no 05).
2. **Desafio de explicação no fim dos atos I, II e III.** A pessoa escreve o raciocínio, confere com uma rubrica e compara com uma resposta-modelo. O texto fica só no aparelho.
3. **Projeto final no mundo 14:** um plano financeiro fictício de 12 meses (orçamento, reserva, cenários e plano B), conferido por uma rubrica de 4 critérios (Reconhecer, Aplicar, Transferir, Avaliar).
4. **Regras reais do Brasil só no mundo 10 e na segunda missão do 12**, em R$, com data de conferência (dezembro de 2026) e fontes oficiais. O resto continua em austrais (₳), com empresas fictícias.
5. **Certificado PMN exige 28 missões** (`supabase/certificados.sql`), e a **carga horária passa de 4 para 16 horas** (28 missões de cerca de 30 minutos, mais os desafios e o projeto final).

## Consequências

- Quem já tinha o certificado de 8 missões continua com o código válido; um certificado novo só sai com as 28 missões.
- O `esquema.sql` do penguin-money e o `certificados.sql` do hub precisam ser rodados de novo no Supabase.
- As 20 URLs de aula novas entram no sitemap do site.
