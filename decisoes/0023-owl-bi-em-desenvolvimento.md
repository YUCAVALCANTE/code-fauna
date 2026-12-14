# 0023 · Owl.bi sai da fila de GDD e entra no ar

- **Data:** 14/12/2026
- **Situação:** aprovada por Yury Cavalcante (pediu, em 14/12/2026, para desenvolver o Owl.bi, com a coruja "muito bonitinha" e casando com a história, porque modelagem é a parte de que ele mais gosta)
- **Produtos afetados:** Owl.bi (repositório YUCAVALCANTE/owl-bi), página da coleção, README, certificados, bloco Code Fauna do site pessoal

## Situação anterior

O Owl.bi (Nº 25 no portfólio da decisão 0013, Studio Experiences) tinha só o GDD conceitual e o site da ementa no próprio repositório (decisão 0019, revisada).

## Decisão

1. **O Owl.bi passa a jogo em desenvolvimento, já jogável.** A primeira versão cobre os mundos 01 a 04 do GDD (Brief, Data, Model e Measures), que são o MVP do próprio GDD: 16 lições e 4 desafios. Os mundos 05 a 12 aparecem no céu como "em breve", com as aulas previstas.
2. **O mapa é o céu do Observatório Mercúrio.** Os 12 mundos são constelações num caminho em zigue-zague (um ato por fileira); o telescópio gira até o mundo escolhido e a coruja Owl, pousada na cúpula, comenta. O texto de estudo fica em "papel de relatório" creme, o que casa com a infografia editorial pedida no GDD.
3. **Bancadas próprias de BI**, todas sem arrastar e com equivalente em texto: árvore de métricas; busca da chave e caça a duplicatas com o total mudando; esquema estrela montado como constelação (escolher a tabela fato, ligar cada dimensão pela coluna certa, deixar tabelas intrusas de fora); montador de medidas com segmentador, conferido contra a resposta em todos os filtros (assim a "média de médias" é pega no filtro em que erra).
4. **Personagens:** o GDD define a Owl, a aprendiz Lia e o diretor Sr. Otávio, sem dizer as espécies dos dois últimos. Na coleção todo personagem é bicho, então Lia passa a ser uma morcega e o Sr. Otávio um jabuti. A Owl é uma coruja-orelhuda caramelo com cachecol azul e broche de estrela.
5. **Base didática:** os quatro passos de Kimball (processo, grão, dimensões, fatos), o guia de esquema estrela da Microsoft para o Power BI, árvores de métricas e o teste de vaidade ("que decisão este número muda?"). O jogo usa nomes de funções em português e em inglês (SOMA e SUM, DIVIDIR e DIVIDE) e não alega compatibilidade total com DAX.
6. **Experiência no modelo do Coral.py e do Silk.web:** endereço raiz abre o jogo (ementa em /owl-bi/ementa/), lição em tela focada, previsão com grau de certeza, pistas em três degraus, "Já sei um pouco", revisão espaçada, caderno, conquistas, sons desligáveis, 16 aulas abertas para busca e auditoria de acessibilidade no CI (axe WCAG 2.2 AA em computador, celular e 320 px, zero problemas).
7. **Conta e certificado:** tabela progresso_bi no projeto Supabase comum; certificado OBI com as 20 lições e desafios e carga horária de 3 h; métricas anônimas com jogo = 'bi'.

## Consequências

- O Studio passa a ter mais um jogo no ar; o Owl.bi sai da lista dos que só têm ementa.
- Ao acrescentar lições, o mínimo do certificado (certificado_cursos.minimo) e a carga horária sobem juntos.
- Os demais jogos da decisão 0012 continuam só com o GDD até ganharem decisão própria.
