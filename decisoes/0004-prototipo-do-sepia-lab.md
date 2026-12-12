# 0004 · Protótipo do Sepia.lab: cinco missões e arte nova

- **Data:** 12/12/2026
- **Situação:** proposta, aguardando aprovação de Yury Cavalcante
- **Produto afetado:** Sepia.lab (GDD v1.0, capítulos 3, 9 e 13)

## Situação anterior

O GDD define o protótipo como "uma missão lógica, uma de dados e uma de IA com dados simulados e feedback" (cap. 13). O capítulo 9 descreve quatro missões demonstrativas: A (alarme, lógica), B (média e mediana, estatística), C (detector, IA) e D (Lumen, IA generativa). A arte conceitual do GDD e o ícone da página da coleção eram estudos simples da sépia.

## Decisão proposta

1. **O protótipo passa de 3 para 5 missões**, todas com etapa de transferência e caderno de campo:
   - Acordar a Echo (Mundo 01 · Signal), nova, porta de entrada e tutorial da interface;
   - A · O alarme que não dispara (Mundo 03 · Gates);
   - B · A média que esconde o problema (Mundo 09 · Distribution);
   - D · Previsão ou invenção (Mundo 10 · Patterns), com a Lumen;
   - C · Um detector aparentemente perfeito (Mundo 16 · Validation).
2. **A arte da Sepia foi redesenhada** em ilustração científica vetorial (barbatana ondulada em toda a volta do manto, cromatóforos, pupila em W, braços curtos), gerada por código no repositório do jogo. O estudo visual do GDD (Figura 1 e capa) e o ícone da página foram trocados pela versão nova. Paleta, ambientação (Observatório Nereida, sonda Echo, domos, linhas batimétricas) e direção artística do capítulo 3 continuam as mesmas.

## Alternativas consideradas

- **Manter só A, B e C.** Mais rápido, mas não testa a entrada na narrativa, não mede transferência e deixa de fora o pilar "Responsabilidade", que é o diferencial do jogo.
- **Seis mundos do MVP de uma vez.** Antecipa trabalho antes de validar se a proposta ensina, contra o critério do cap. 13.

## Justificativa

- A missão A começa no Mundo 03; sem uma missão do Mundo 01, o primeiro contato já exige ler regras e a narrativa não tem onde começar.
- O GDD diz que a demonstração não conta como domínio e que uma missão equivalente confirma a aprendizagem (cap. 4), e a rubrica tem o nível "transferir" (cap. 11). Sem transferência, o protótipo só mede acertos no exemplo visto.
- A Lumen (IA generativa falível) é o que separa o Sepia.lab do Coral.py; testá-la cedo valida a proposta central.
- O tempo total fica em cerca de 36 minutos, com sessões de 6 a 8 minutos, dentro do formato do GDD.

Análise completa: `docs/avaliacao-do-prototipo.md` no repositório YUCAVALCANTE/sepia-lab.

## Impactos

- Novo repositório YUCAVALCANTE/sepia-lab (MIT para código, CC BY 4.0 para `conteudo/`, como Coral.py e Silk.web). Criado privado; vira público e ganha GitHub Pages quando o protótipo for aprovado.
- Quatro das cinco missões caem em mundos do MVP (01, 03, 09, 16), então o trabalho é aproveitado na etapa seguinte.
- O Sepia.lab continua "Em breve" na página da coleção até ser publicado em `/sepia-lab/` (seção 18 do documento mestre).

## Validação

Testes com pessoas usando o critério do GDD para sair do protótipo: entendem o objetivo e as interações. Observar uso da demonstração completa e acerto da transferência sem ela.
