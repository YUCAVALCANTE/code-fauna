# Como contribuir

Que bom ter você aqui! *[English summary at the end.](#english)*

A Code Fauna nasceu de uma ideia simples: tecnologia não é bicho de sete cabeças. Eu mantenho a coleção, mas não quero que ela dependa só de mim. Por isso deixo melhorias abertas nas issues: se você olhar uma e quiser fazer, pode fazer. Eu confiro com você antes de entrar no ar.

Não precisa ser especialista. Se uma lição não fez sentido para você, contar isso já é uma contribuição, porque outra pessoa pode ter travado no mesmo lugar.

## Jeitos de ajudar

- **Contar onde travou.** Diga o jogo, a missão e o que não ficou claro. Pode mandar print.
- **Avisar de um erro.** Diga onde estava, o que aconteceu e o que você esperava. Se for problema de tela, diga também o aparelho e o navegador.
- **Revisar textos.** Português mais claro, inglês mais natural.
- **Testar a acessibilidade.** Com leitor de tela, só com o teclado, com a letra aumentada.
- **Escrever código.** Corrigir uma falha ou fazer uma das melhorias abertas.

O que é de um jogo só vai nas issues do repositório dele (a lista está no [README](README.md#a-coleção)). O que vale para a coleção inteira vai nas [issues daqui](https://github.com/YUCAVALCANTE/code-fauna/issues).

**Achou uma falha de segurança?** Não abra issue pública. Vá na aba **Security** do repositório e clique em **Report a vulnerability** ([aqui está a deste](https://github.com/YUCAVALCANTE/code-fauna/security/advisories/new)). Só você e eu vemos o relato.

## Sua primeira contribuição

Nunca usou o GitHub? O [Weaver.hub](https://yucavalcante.com/weaver-hub/), um dos jogos da coleção, ensina issue, fork, branch e pull request do zero.

### 1. Escolha uma issue e avise

As marcadas como [`good first issue`](https://github.com/search?q=user%3AYUCAVALCANTE+is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22&type=issues) são boas para começar. Escreva um comentário dizendo que vai fazer, para duas pessoas não fazerem a mesma coisa. Se desistir no meio, tudo bem: só avise, para outra pessoa poder pegar.

Teve uma ideia que não está nas issues? Abra uma antes de começar, principalmente se a mudança for grande. Assim a gente combina o caminho e você não perde trabalho.

### 2. Copie o jogo e rode no seu computador

Você precisa do [Git](https://git-scm.com/) e do [Python 3](https://www.python.org/). Para os testes de muitos jogos, também do [Node.js](https://nodejs.org/) 22 ou mais novo.

Clique em **Fork** na página do repositório e depois, trocando `SEU-USUARIO` pelo seu nome no GitHub (o exemplo usa o Silk.web):

```sh
git clone https://github.com/SEU-USUARIO/silk-web.git
cd silk-web
git switch -c corrige-texto-da-licao
python3 -m http.server 8000
```

Abra http://localhost:8000/ e o jogo está rodando. No Windows, se `python3` não funcionar, use `python`. Abrir o `index.html` com dois cliques não funciona: precisa ser pelo servidor.

### 3. Leia o guia do jogo e faça a mudança

Cada jogo tem o seu `CONTRIBUTING.md`, que diz onde ficam as lições e quais testes rodar. Quando ele disser algo diferente deste guia, vale o do jogo.

Em todos eles:

- **Português e inglês sempre juntos.** Se um idioma for difícil para você, diga no pull request e a gente resolve.
- **Linguagem simples e acolhedora.** Frases curtas, sem punir nem apressar quem está aprendendo.
- **Para todo mundo.** Tem que funcionar no celular e só com o teclado, e a cor nunca pode ser a única pista.
- **Não mude o `id` de uma lição ou exercício já publicado.** É ele que guarda o progresso das pessoas.
- **Cada jogo tem a sua cara.** Mascote, arte e história são próprios de cada um. Mudanças de identidade, currículo ou escopo a gente conversa antes e registra em [`decisoes/`](decisoes/).

### 4. Teste e envie

Rode os testes que o guia do jogo indica e jogue a parte que você mudou. Depois:

```sh
git add .
git commit -m "Corrige o texto da lição"
git push -u origin corrige-texto-da-licao
```

O GitHub vai mostrar um botão para abrir o pull request. Conte **o que mudou** e **como testar**, ponha um print se mexeu na tela e escreva o número da issue. Prefira um pull request pequeno, com um assunto só.

## O que acontece depois

1. Os testes automáticos rodam. No seu primeiro pull request, eles podem esperar a minha liberação.
2. Eu confiro: se resolve a issue, se o conteúdo está certo, se os dois idiomas dizem a mesma coisa, se funciona no celular e no teclado e se combina com o jogo.
3. Se precisar de ajuste, eu comento no próprio pull request. Pedido de ajuste não é reprovação, é parte do caminho.
4. Com tudo certo, eu faço o merge e a sua mudança vai para o ar.

Nada entra sem essa conferência. Se eu demorar, pode comentar de novo na issue ou no pull request.

## Mexer neste repositório

Aqui ficam a página da coleção, os documentos e as decisões. Duas coisas para saber:

- O `index.html` é gerado. Mude `ferramentas/gerar_pagina.py` e rode `python3 ferramentas/gerar_pagina.py`.
- As ementas dos jogos futuros e as páginas de privacidade e termos também são geradas. Antes de enviar, rode:

```sh
python3 ferramentas/gerar_ementas_futuras.py --conferir
python3 ferramentas/gerar_privacidade.py --conferir
python3 ferramentas/seguranca.py .
```

## Respeito

Aqui tem gente dando o primeiro passo. Pergunta básica é bem-vinda, e crítica é sobre o trabalho, nunca sobre a pessoa.

## Licença das contribuições

Ao contribuir, você concorda que o código entra sob a [AGPL-3.0](LICENSE) e o conteúdo e a arte sob a [CC BY-NC-SA 4.0](LICENSE-CONTEUDO), como o resto do projeto. Envie só o que você fez ou tem permissão para usar.

---

## English

I'm glad you're here! I maintain Code Fauna, but I don't want it to depend on me alone, so I leave improvements open as issues. If you see one you'd like to build, go ahead. I check everything with you before it goes live.

- **You don't need to be an expert.** Telling me where a lesson lost you is already a contribution. So is making the English sound more natural.
- **Where to write:** problems with one game go to that game's repository; anything about the whole collection goes to the [issues here](https://github.com/YUCAVALCANTE/code-fauna/issues). English is welcome.
- **Security problems:** please don't open a public issue. Use **Security → Report a vulnerability** in the repository.
- **Pick an issue** ([`good first issue`](https://github.com/search?q=user%3AYUCAVALCANTE+is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22&type=issues) is a good start) and comment that you're taking it. For big changes, open an issue first.
- **Run a game:** fork and clone it, run `python3 -m http.server 8000` in its folder and open http://localhost:8000/.
- **Follow the game's own `CONTRIBUTING.md`** for where things live and which tests to run. Everywhere: keep Portuguese and English together, use simple and kind language, make it work on phones and by keyboard, and never change a published `id`, because it stores people's progress.
- **Open a small pull request** saying what changed and how to test it. Automated tests run, I review it, and once everything is right I merge it.

By contributing, you agree that code is licensed under AGPL-3.0 and content and art under CC BY-NC-SA 4.0. New to GitHub? [Weaver.hub](https://yucavalcante.com/weaver-hub/), one of the games, teaches it from scratch.
