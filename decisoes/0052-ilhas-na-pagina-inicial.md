# 0052 · A página inicial mostra todos os jogos em dez ilhas

- **Data:** 30/12/2026
- **Situação:** aprovada por Yury Cavalcante em 30/12/2026, depois de comparar três protótipos
- **Produtos afetados:** página da coleção (/code-fauna/)

## Contexto

No celular, a página tinha 32.784 px de altura, perto de 49 telas, e o primeiro botão "Jogar" só aparecia depois de umas dez. Os jogos ficavam em pôsteres abertos, um embaixo do outro, com o nome do bicho em destaque. Quem chega sem conhecer a coleção não sabe o que "Coral.py" ensina.

Foram feitos três protótipos. O primeiro trocava o bicho conforme uma palavra e destacava um jogo só. O segundo listava todos os jogos, mas era simples demais e não conversava com o site. O terceiro, escolhido, evolui a página que já existia.

## Decisão

- **Ordem da página:** capa em pixel, planeta, ilhas, manifesto, "Feito às claras" e rodapé.
- **Capa:** a mesma cena, com menos texto e dois botões, "Ver os 49 jogos" e "Girar o planeta". Os botões de cenário e o "São Paulo agora" continuam na capa.
- **Ilhas:** o planeta desenrolado. Cada trilha é uma ilha em pixel, com as cores e o cenário do continente dela, e todos os jogos da trilha à vista.
- **O assunto vem primeiro:** a placa de cada bicho traz o assunto em destaque ("Python", "Criar sites", "Excel e planilhas") e o nome do jogo embaixo. Nenhum jogo aparece mais que o outro.
- **Cartaz:** tocar num bicho abre o pôster do jogo numa janela, com o botão Jogar.
- **Celular:** tocar num continente leva à ilha dele. No computador, o planeta continua abrindo a lista ao lado.
- **Saem:** as abas Cursos profissionais e Experiências Studio e os pôsteres abertos na página. As categorias e a numeração não mudam, e o cartaz continua dizendo quando o jogo é Studio.

## Impactos

- `ferramentas/gerar_pagina.py` escreve as ilhas. Jogo novo entra sozinho; a linha dele em `ASSUNTO` define o texto da placa.
- Arquivos novos: `css/ilhas.css`, `js/ilhas.js` e `testes/ilhas.mjs`, que roda no mesmo fluxo do teste do planeta.
- Endereços antigos continuam valendo: `#coral-py` abre o cartaz, `#grupo-04` vai à ilha, e `#jogos`, `#core` e `#studio` vão às ilhas.
- Sem JavaScript, o bicho leva direto ao jogo.
