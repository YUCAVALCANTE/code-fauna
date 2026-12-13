# 0014 · Bison.sys sai da fila de GDD e entra no ar

- **Data:** 13/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 13/12/2026, o desenvolvimento do Bison.sys com autonomia, começando fácil e com mundos detalhados além do GDD)
- **Produtos afetados:** Bison.sys (repositório YUCAVALCANTE/bison-sys), página da coleção, README, certificados, bloco Code Fauna do site pessoal

## Situação anterior

A decisão 0012 guardou 21 jogos só com o GDD conceitual, sem página nem ementa, até cada um ganhar decisão própria. O Bison.sys (Nº 04 no portfólio da decisão 0013, trilha 01 · Fundamentos computacionais) estava nesse grupo, com repositório privado e um cartão pequeno em "O que vem aí".

## Decisão

1. **O Bison.sys passa a jogo em desenvolvimento, já jogável.** A primeira versão cobre os mundos 01 a 04 (do bit à porta lógica, ao somador e à memória), com 12 missões. Sai de "O que vem aí" e ganha pôster grande com Jogar.
2. **Experiência no modelo do Coral.py e do Silk.web:** o endereço raiz abre o jogo (ementa em /bison-sys/ementa/), oficina viva com o mascote, jornada com nível, XP e sequência, trilha com os 12 mundos (05 a 12 travados como "em breve"), missão em tela focada, teste "Já sei um pouco", revisão espaçada, sons desligáveis e auditoria de acessibilidade no CI (axe WCAG 2.2 AA, zero problemas).
3. **Mundos detalhados além do GDD.** O GDD define 12 mundos e o tema de cada um. O repositório do jogo acrescenta, em docs/mundos.md, competências, missões, mitos comuns e pontos de checagem por mundo, com base no currículo da ACM/IEEE (CS2023), no nand2tetris e no CS Unplugged. O GDD continua sendo a referência; esse detalhamento é a leitura do jogo sobre ele.
4. **Identidade:** pixel art 16-bit desenhada em código (SVG nítido), paleta couro #3B2416, âmbar #D9A066, creme #F6EBDC, LED #F2B544 e fósforo #7CD992. Personagens: Bison (guia), Faísca (aprendiz) e Quartzo (mentor), na Oficina Sílex com a máquina Sílex-8.
5. **Conta e certificado:** tabela progresso_sys no projeto Supabase comum; certificado BSY com as 12 missões e carga horária de 6 h; métricas anônimas com jogo = 'sys'.

## Consequências

- A página da coleção conta mais um jogo no ar; o cartão de "O que vem aí" do Bison.sys sai.
- Ao acrescentar missões, o mínimo do certificado (certificado_cursos.minimo) sobe junto.
- Os demais jogos da decisão 0012 continuam só com o GDD até ganharem decisão própria.
