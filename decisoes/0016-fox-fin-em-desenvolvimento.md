# 0016 · Fox.fin sai da fila de GDD e começa a ser desenvolvido

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, que o curso de finanças e Excel começasse a ser desenvolvido seguindo o prompt oficial de jogo novo, `docs/prompt-novo-jogo.md`)
- **Produtos afetados:** Fox.fin (repositório YUCAVALCANTE/fox-fin), certificados (`js/certificado.js`, `docs/certificados.md`); depois do lançamento, página da coleção, README e bloco Code Fauna do site pessoal

## Situação anterior

A decisão 0012 guardou o Fox.fin (Nº 27 no portfólio da decisão 0013, Code Fauna Studio) entre os jogos só com GDD conceitual, com repositório privado e cartão pequeno em "O que vem aí".

## Decisão

1. **O Fox.fin passa a jogo em desenvolvimento.** O repositório recebe a primeira versão jogável (PR 1 do fox-fin), ainda privado até a verificação final.
2. **MVP em dois lotes.** O GDD define como MVP os sete primeiros mundos. O **lote 1** cobre os mundos 01 a 04 (Foundations, Sheets, Time Value, Economy), com 8 missões, e já fecha um arco completo: estrutura de modelo → planilha auditável → valor do dinheiro no tempo (até VPL e TIR) → inflação, taxas equivalentes e câmbio. O **lote 2** traz os mundos 05 a 07 (Accounting, Revenue, Costs). O jogo pode ser lançado com o lote 1, como os outros jogos da coleção; o mapa mostra os 20 mundos, com os futuros "em breve".
3. **Experiência no modelo do Coral.py e do Silk.web**, sobre a base técnica do Finch.stat: raiz abre o jogo (ementa em /fox-fin/ementa/), cena viva com a Fox, jornada com nível, XP e sequência, lição em tela focada, previsão com grau de certeza, pistas em três níveis, caso novo de transferência, diagnóstico "Já sei um pouco", revisão espaçada, caderno do analista, conquistas, sons desligáveis e auditoria de acessibilidade no CI (zero problemas).
4. **Bancadas próprias:** uma planilha interativa no navegador (entradas, fórmulas com referências, barra fx, "mostrar fórmulas" e checagens), gráfico de juros simples × compostos, linha do tempo do VPL com taxa de desconto móvel e comparação entre atalho e conta certa de taxas. As fórmulas são lidas por um interpretador próprio, sem `eval`, para manter a CSP.
5. **Identidade:** paleta do GDD (verde profundo #1F4D3F, marfim #F8F3E6, grafite #1E2B2A, cobre #B4643A, azul #2F5D8A), fontes Source Serif 4, Atkinson Hyperlegible e IBM Plex Mono; Fox (raposa de óculos e gravata azul), Tino, Vera e o Comitê, no Instituto Meridian.
6. **Conteúdo:** casos e números fictícios e datados; idioma separado de jurisdição; nada é recomendação de investimento nem consultoria tributária.
7. **Conta e certificado:** tabela `progresso_fin` no projeto Supabase comum; certificado **FFN** com as 8 missões e carga horária de 3 h (176 min pela fórmula do próprio jogo); métricas anônimas com jogo = 'fin'.

## Consequências

- Só na verificação final o Fox.fin sai de "O que vem aí" e ganha pôster com Jogar, junto com o site, o README do perfil e o sitemap.
- No lote 2, o mínimo do certificado (`certificado_cursos.minimo`) e a carga horária sobem juntos.
- "Finanças pessoais" continua no Penguin.money e planilhas do dia a dia no Squirrel.sheet; o Fox.fin fica com modelagem, planejamento e avaliação empresarial.
