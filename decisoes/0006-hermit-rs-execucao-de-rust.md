# 0006 · Hermit.rs: como o jogo compila e roda Rust

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante em 12/12/2026
- **Produto afetado:** Hermit.rs

## Contexto

O GDD do Hermit.rs exige que as missões sigam as regras reais de Rust: o mundo só muda quando a solução satisfaz critérios verificáveis, o jogo distingue erro de compilação, falha de execução e resultado incorreto, e mostra o diagnóstico original do compilador sempre que possível (seções 05 e 12).

Coral.py roda Python no próprio navegador com Pyodide, sem servidor. Para Rust não existe equivalente maduro, então esta é a primeira decisão técnica do jogo: ela define a arquitetura, o custo de manutenção e se o jogo funciona sem internet.

## Alternativas avaliadas

| Opção | Como funciona | A favor | Contra |
|---|---|---|---|
| **A. Rust Playground** (play.rust-lang.org) | O navegador envia o código ao serviço oficial da comunidade Rust, que compila com o `rustc` real e devolve a saída e os diagnósticos. | Compilador e mensagens reais; nenhum servidor nosso; gratuito; aceita chamadas de qualquer site (o código do serviço libera CORS e o mdBook, usado em livros de Rust hospedados em qualquer domínio, chama o mesmo endpoint). | Depende de um serviço de terceiros sem garantia de disponibilidade nem de limites de uso; exige internet; cada execução leva alguns segundos; o código do jogador sai do navegador. |
| **B. Compilador no navegador** | `rustc` ou Miri compilados para WebAssembly (projetos `rubrc` e `rubri`). | Funciona offline e sem terceiros, como o Pyodide no Coral.py. | Experimental: `rubrc` está parado e não é recomendado para produção; `rubri` é prova de conceito, muito lento e desliga verificações. Download pesado. |
| **C. Verificador próprio** | O jogo simula as regras (move, Copy, empréstimos) em JavaScript para missões fechadas. | Instantâneo, offline, controle total. | Não é Rust de verdade: viola o pilar de fidelidade do GDD, não gera diagnósticos reais e cada regra simulada vira risco de ensinar errado. |

Também foi visto o BrowserPod 3.0 (Leaning Technologies), que roda binários Rust no navegador, mas ainda não compila no navegador e exige chave de API de um produto comercial.

## Proposta

Adotar a **opção A como motor principal**, com três salvaguardas:

1. **Uma camada própria de execução.** Todo o jogo fala com uma única interface (`compilar(código) → { tipo: compilação | execução | resultado, saída, diagnósticos }`). Trocar o Playground por um servidor próprio ou, no futuro, por um compilador no navegador muda só essa camada.
2. **Verificação por testes ocultos.** Cada missão junta ao código do jogador um conjunto de testes escondidos e lê o resultado. Assim o jogo reconhece soluções alternativas corretas, como pede a seção 12 do GDD.
3. **Partes sem compilação.** Previsão, leitura de diagnóstico e explicação usam respostas e diagnósticos pré-gravados (gerados com o `rustc` real na hora de escrever a missão). O jogador só espera o servidor no passo de reparo, e o jogo avisa com clareza quando o serviço estiver fora do ar.

Plano de saída: se o Playground ficar instável ou impuser limites, hospedar uma instância própria (o projeto é open source, com licença MIT ou Apache-2.0) e reavaliar a opção B quando amadurecer.

## Justificativa

A é a única opção que hoje entrega o que o GDD considera inegociável: regras reais da linguagem e diagnósticos originais, sem custo de infraestrutura para começar. As salvaguardas reduzem a dependência e mantêm aberta a porta para as outras opções.

## Impactos

- O Hermit.rs passa a precisar de internet nas missões de reparo, diferente do Coral.py. Isso deve aparecer na página do jogo.
- Privacidade: o código digitado é enviado ao serviço do Playground. A política de privacidade do jogo precisa dizer isso, e o jogo não envia nenhum dado pessoal junto.
- O protótipo de descoberta (tutorial e três missões de ownership) pode ser feito com HTML e JavaScript puros, aproveitando a base do Coral.py e do Silk.web.

## Validação

No protótipo de descoberta, medir o tempo de resposta e a taxa de falhas do Playground, e conferir se os diagnósticos reais ajudam o jogador a distinguir move, Copy e empréstimo.

## Referências

- Código do Rust Playground (configuração de CORS): https://github.com/rust-lang/rust-playground
- mdBook chamando o Playground: https://github.com/rust-lang/mdBook (crates/mdbook-html/front-end/js/book.js)
- rubri: https://github.com/LyonSyonII/rubri
- rubrc: https://github.com/oligamiq/rubrc
- BrowserPod e Rust: https://labs.leaningtech.com/blog/browserpod-rust
