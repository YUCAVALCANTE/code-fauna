# 0009 · Licenças da coleção: AGPL-3.0, CC BY-NC-SA 4.0 e política de marca

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante
- **Produtos afetados:** todos os jogos, o Morpho.ux e este repositório

## Situação anterior

Coral.py, Silk.web e Sepia.lab usavam MIT no código e CC BY 4.0 no conteúdo. As duas licenças permitem que qualquer pessoa copie o trabalho, feche o código e o venda, desde que cite a autoria. Este repositório e os jogos novos estavam sem licença definida (documento mestre, seção 16).

## Problema

A Code Fauna existe para democratizar o ensino de tecnologia de graça. O projeto exigiu muito trabalho (motor, back-end, currículo, arte). Com MIT e CC BY 4.0, alguém poderia pegar esse trabalho e vendê-lo em cursos pagos, que é o oposto do objetivo.

## Decisão

| O quê | Licença | Efeito prático |
|---|---|---|
| Código (jogos, página, ferramentas, testes) | **AGPL-3.0** | Continua open source. Quem copiar ou modificar tem que manter o código aberto sob a mesma licença, inclusive quando só hospeda o jogo num site. |
| Conteúdo (lições, missões, textos, personagens, arte original, GDDs, documentos) | **CC BY-NC-SA 4.0** | Uso livre em aulas e projetos sem fins lucrativos, citando a fonte e compartilhando adaptações sob a mesma licença. Uso comercial proibido. |
| Nomes, logos, ícones e mascotes como marca | **[Política de marca](../MARCA.md)** | Forks publicados precisam de outro nome e outra logo. Uso em produtos, cursos pagos ou anúncios precisa de autorização por escrito. |

Os jogos novos já nascem com essas licenças. Bibliotecas e fontes de terceiros mantêm as licenças delas (Pyodide MPL 2.0, supabase-js MIT, fontes SIL OFL etc.), registradas nas páginas de créditos.

## Alternativas consideradas

1. **Manter MIT e CC BY 4.0.** Descartada: permite exatamente a cópia comercial que se quer evitar.
2. **PolyForm Noncommercial no código.** Proíbe todo uso comercial, mas deixa de ser open source pela definição da Open Source Initiative e afasta contribuidores. Descartada em favor da AGPL, que protege sem deixar de ser open source.

## Transição

- Toda a autoria do código e do conteúdo é de Yury Cavalcante, então a troca não depende de autorização de terceiros.
- A troca vale daqui pra frente. As versões publicadas antes desta decisão continuam disponíveis sob MIT e CC BY 4.0 para quem já as obteve; isso não pode ser revogado.
- Contribuições futuras entram sob AGPL-3.0 (código) e CC BY-NC-SA 4.0 (conteúdo), como diz o CONTRIBUTING de cada jogo.

## Impactos

- LICENSE, conteudo/LICENSE, README, CONTRIBUTING, termos e créditos de cada jogo publicado são atualizados.
- Este repositório ganha LICENSE (AGPL-3.0), LICENSE-CONTEUDO (CC BY-NC-SA 4.0) e MARCA.md.
- O documento mestre continua na v2.0; uma próxima versão pode citar esta decisão na seção de licenças.

## Próximos passos recomendados

- Registrar a marca "Code Fauna" (e, se fizer sentido, os nomes dos jogos) no INPI, com orientação de um especialista em propriedade intelectual. A política de marca vale como regra do projeto, mas o registro é o que dá proteção legal forte.
- Esta decisão não é aconselhamento jurídico.
