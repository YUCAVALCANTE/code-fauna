# 0029 · Cenário no ritmo de São Paulo

- **Data:** 22/12/2026
- **Situação:** aprovada (pedida e aprovada por Yury Cavalcante em 22/12/2026)
- **Produtos afetados:** página da coleção (/code-fauna/) e política de privacidade

## Decisão

1. **Dia e noite** seguem o nascer e o pôr do sol em São Paulo, calculados no próprio navegador, com céu alaranjado na transição. O botão Dia/Noite (decisões 0025 e 0028) deixa de existir.
2. **Tempo real:** céu aberto, nublado, chuva leve, chuva ou tempestade, conforme o Open-Meteo para São Paulo. Se o serviço não responder, o céu fica aberto.
3. **Estação:** começa na de São Paulo. A pessoa pode trocar, e a troca vale até fechar a aba. No inverno do cenário, a chuva vira neve.
4. Continua a escolha entre floresta e oceano, guardada no navegador.

## Alternativas consideradas

- Usar o local de cada visitante: exigiria o aviso de permissão do navegador logo na entrada.

## Consequências

- O navegador de quem visita consulta o Open-Meteo; isso está na política de privacidade e o crédito fica no rodapé.
- O clarão dos raios é fraco e isolado (no máximo um a cada 9 segundos, em média) e não aparece com "reduzir movimento".
