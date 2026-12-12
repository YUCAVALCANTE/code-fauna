# 0010 · Tern.net: início antecipado com a página da ementa

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu o site inicial do Tern.net e a criação do repositório)
- **Produto afetado:** Tern.net (GDD v1.0; documento mestre v2.0, seção 17)

## Situação anterior

O roadmap do documento mestre coloca o Tern.net na fase IV (Systems), junto com o Mantis.sec, depois das fases I a III. O jogo não tinha repositório e aparecia como "Em breve" na página da coleção.

## Decisão

1. **O Tern.net começa antes da fase IV**, em paralelo aos outros jogos, como o autor já fez com Hermit.rs e Sepia.lab. A ordem das fases continua valendo como referência de validação, não como trava para começar.
2. **Novo repositório YUCAVALCANTE/tern-net** (criado privado; vira público e ganha GitHub Pages quando o autor aprovar). Licenças da decisão 0009: AGPL-3.0 no código, CC BY-NC-SA 4.0 nos textos e na arte.
3. **Primeira entrega: só a página do curso**, com a ementa dos 10 mundos, a jornada em quatro atos, o ciclo da missão, a missão de referência "A ilha isolada", os personagens e o projeto final, sem atividade jogável. O conteúdo segue o GDD sem mudanças de currículo.
4. **Mapa animado do arquipélago** como peça visual: as ilhas são os mundos, mensagens simuladas escolhem o caminho com menos saltos e enlaces caem de tempos em tempos. A página avisa que tudo é simulado (risco de design do GDD, cap. 7: não interpretar números simulados como medições reais).

## Alternativas consideradas

- **Esperar a fase IV.** Descartada: o autor quer trabalhar em cada jogo quando tiver a ideia, e a página não compromete a validação das fases anteriores.
- **Pasta dentro deste repositório.** Descartada: fugiria do padrão de um repositório por jogo (decisão 0001) e publicaria um caminho dentro de /code-fauna/.

## Impactos

- O Tern.net continua "Em breve" na página da coleção até haver uma versão jogável em `/tern-net/` (seção 18 do documento mestre). A página da ementa pode ser publicada antes, a critério do autor.
- Identidade visual da página segue o GDD (cap. 2): minimalismo geométrico, paleta #234C66, #679CC4, #E5BB57, #6CA8A7 e #F2F4EF. Fontes escolhidas: Space Grotesk (títulos), Atkinson Hyperlegible (texto) e IBM Plex Mono (rótulos), todas SIL OFL e servidas pelo próprio site.
- Próximo passo sugerido: protótipo do MVP do GDD (mapa de nós e enlaces, envio de mensagens, DNS e comparação de latências), começando pelo Mundo 01 e pela missão "A ilha isolada".
