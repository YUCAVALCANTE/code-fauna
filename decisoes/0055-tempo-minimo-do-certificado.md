# 0055 · Tempo mínimo para emitir o certificado

- **Data:** 01/01/2027
- **Situação:** proteção aprovada por Yury Cavalcante em 31/12/2026; valores propostos na entrega
- **Produtos afetados:** os 49 jogos com certificado, o banco e a política de privacidade

## Contexto

O banco só emite o certificado se o progresso salvo na conta mostrar o curso completo. Mas quem grava esse progresso é o navegador: uma pessoa com conhecimento técnico podia gravar um curso inteiro de uma vez e emitir o certificado em segundos.

## Decisão

- Na primeira vez que uma conta grava progresso num jogo, o servidor anota a hora. O certificado só sai depois do tempo mínimo do curso.
- O mínimo é um quarto da carga horária, em horas corridas: de 45 minutos (Sepia.lab e Morpho.ux) a 5 horas e 30 minutos (Koala.app).
- Se faltar tempo, o jogo diz quanto falta e a partir de que hora voltar.
- Quem já tem certificado reemite sempre. Quem já tinha o curso completo na conta não espera.
- Quem jogou sem conta até 31/12/2026 conta desde o primeiro dia de estudo registrado no aparelho, se entrar até 31/03/2027.

## Alternativas

- **Metade ou mais da carga horária:** barraria quem já conhece o assunto e faz o curso numa tarde.
- **Fazer esperar quem jogou sem conta:** mais seguro, mas injusto com quem seguiu as regras da época.
- **Conferir as respostas no servidor:** protege mais e custa mais; fica para uma segunda etapa.

## Consequências

- Forjar um curso deixa de dar certificado na hora. Quem forjar e esperar o tempo passar ainda consegue.
- Até 31/03/2027, quem também forjar datas de dezembro de 2026 escapa da espera.
- Guardamos um dado novo: a data e a hora da primeira gravação de cada conta em cada jogo. A política de privacidade diz isso.
