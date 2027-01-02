# SEO dos jogos

Ninguém pesquisa "Code Fauna". As pessoas pesquisam o assunto: "curso de Python grátis", "aprender Rust", "curso de UI UX gratuito". Por isso **cada jogo precisa ser encontrado sozinho**, pela busca do assunto dele. Este documento é o padrão que todo jogo segue antes e depois de ir ao ar.

## O que esperar

- Buscas genéricas como "curso de Python grátis" são muito disputadas (Curso em Vídeo, Alura, FGV, Udemy, Coursera). Subir nelas leva meses e depende de links de outros sites.
- O caminho é começar pelas buscas em que o jogo é diferente ("jogo para aprender Python", "aprender Rust jogando") e ir subindo.
- O Google mostra o que consegue ler. Uma página que só aparece depois do JavaScript rodar é quase vazia para ele.

## Situação em dezembro de 2026

Todos os jogos têm título, descrição e (quase todos) canonical e imagem de compartilhamento. O problema comum: o `index.html` de cada jogo tem cerca de 2 KB, **sem nenhum `<h1>` e sem texto visível**, porque o jogo inteiro é montado por JavaScript. Nenhum jogo usa o dado estruturado `Course`.

## Checklist de cada jogo

1. **Título com a busca principal**, até cerca de 60 caracteres, com o nome do jogo no fim. Ex.: `Curso de Python grátis e jogando, do zero · Coral.py`.
2. **Descrição** de até cerca de 155 caracteres, com "grátis", "do zero" e o que a pessoa vai conseguir fazer.
3. **Texto de verdade no HTML**, antes do JavaScript: um `<h1>` com a busca principal, um parágrafo do que o jogo ensina, a lista dos mundos (`<h2>` ou lista) e para quem é. O jogo pode substituir esse bloco quando carregar, mas ele precisa estar no arquivo.
4. **Dados estruturados `Course`** (modelo abaixo), com preço zero, idioma, nível e lista de módulos.
5. **Canonical** `https://yucavalcante.com/<repo>/`, **og:image** 1200x630 e **twitter:card** `summary_large_image`.
6. **Uma página por mundo** (opcional, mas é o que mais traz busca de cauda longa): `/<repo>/mundos/listas/` com título "Listas em Python: aula grátis com exercícios", texto do conceito e um botão "Jogar este mundo".
7. **Sitemap**: ao lançar o jogo (e cada página de mundo), acrescentar as URLs em `sitemap.xml` do repositório `yucavalcante.github.io`. É o único sitemap do domínio.
8. **Search Console**: depois do lançamento, pedir a indexação da URL do jogo em "Inspeção de URL".
9. **Links de fora**: post de lançamento no LinkedIn e no Medium, pedir inclusão em listas de cursos grátis e divulgar nas comunidades do assunto.

## Buscas-alvo e título sugerido

| Jogo | Busca principal | Buscas de apoio | Título sugerido |
|---|---|---|---|
| Coral.py | curso de Python grátis | aprender Python jogando, Python do zero, jogo para aprender Python, pandas grátis | Curso de Python grátis e jogando, do zero · Coral.py |
| Silk.web | curso de HTML e CSS grátis | aprender JavaScript do zero, jogo para aprender HTML, curso de front-end grátis | Curso de HTML, CSS e JavaScript grátis, jogando · Silk.web |
| Sepia.lab | curso de lógica de programação grátis | introdução à ciência de dados grátis, aprender inteligência artificial do zero | Lógica de programação, dados e IA grátis, jogando · Sepia.lab |
| Hermit.rs | curso de Rust grátis | aprender Rust do zero, Rust em português, jogo para aprender Rust | Curso de Rust grátis em português, jogando · Hermit.rs |
| Heron.arch | curso de arquitetura de software grátis | arquitetura de software, SOLID, arquitetura hexagonal, DDD, microsserviços, ADR, resiliência, padrões de projeto | Curso de arquitetura de software grátis, jogando · Heron.arch |
| Morpho.ux | curso de UI UX grátis | aprender UX do zero, curso de design de interface gratuito, UX sem programar | Curso de UI e UX grátis, sem programar · Morpho.ux |
| Fox.fin | curso de modelagem financeira grátis | curso de Excel financeiro grátis, VPL e TIR na prática, modelagem financeira do zero, valuation para iniciantes | Curso de modelagem financeira e Excel grátis · Fox.fin |
| Mole.sql | curso de SQL grátis | aprender SQL do zero, banco de dados para iniciantes, jogo para aprender SQL | Curso de SQL grátis e jogando, do zero · Mole.sql |
| Beaver.flow | curso de engenharia de dados grátis | pipeline de dados para iniciantes, ETL do zero | Engenharia de dados grátis, do zero · Beaver.flow |
| Raven.sh | curso de Linux grátis | aprender Git do zero, terminal Linux para iniciantes, DevOps grátis | Curso de Linux e Git grátis, jogando · Raven.sh |
| Tern.net | curso de redes de computadores grátis | aprender redes do zero, TCP/IP para iniciantes | Curso de redes de computadores grátis · Tern.net |
| Mantis.sec | curso de segurança da informação grátis | cibersegurança para iniciantes, segurança defensiva do zero | Curso de cibersegurança grátis, do zero · Mantis.sec |
| Nautilus.math | matemática para programação grátis | matemática computacional, álgebra linear para programadores | Matemática para programação grátis · Nautilus.math |
| Finch.stat | curso de estatística grátis | estatística do zero, estatística para ciência de dados, probabilidade e inferência para iniciantes | Curso de estatística grátis, do zero · Finch.stat |
| Squirrel.sheet | curso de Excel grátis | aprender Excel do zero, fórmulas do Excel, PROCV e SE, Google Planilhas para iniciantes | Curso de Excel grátis do zero · Squirrel.sheet |
| Owl.bi | curso de BI grátis | curso de Power BI grátis, modelagem de dados, esquema estrela, tabela fato e dimensão, medidas DAX, KPI e métricas | Curso de BI grátis: Power BI, modelagem e métricas · Owl.bi |
| Elephant.gov | curso de governança de dados grátis | governança de dados do zero, LGPD na prática, qualidade de dados, catálogo e linhagem de dados, governança de IA | Curso de governança de dados e IA grátis, jogando · Elephant.gov |
| Turtle.geo | curso de geoprocessamento com Python grátis | geopandas para iniciantes, shapely, sistemas de coordenadas e EPSG, mapas em Python, NDVI em Python, análise espacial | Curso de geoprocessamento com Python grátis · Turtle.geo |
| Raccoon.ml | curso de machine learning grátis com Python | scikit-learn para iniciantes, baseline, validação cruzada, overfitting, matriz de confusão, pipeline do scikit-learn, k-means, PCA | Curso de machine learning grátis, com Python · Raccoon.ml |
| Axolotl.dl | curso de deep learning grátis | redes neurais do zero, backpropagation, gradiente descendente, CNN, transformers e atenção, overfitting e regularização | Curso de deep learning grátis: redes neurais, jogando · Axolotl.dl |
| Meerkat.bot | curso de RAG e agentes de IA grátis | aplicações com IA em Python, RAG do zero, busca híbrida, saída estruturada, ferramentas e agentes, avaliação de LLM, injeção de prompt | Curso grátis de aplicações com IA, RAG e agentes · Meerkat.bot |
| Armadillo.ts | curso de TypeScript e React grátis | aprender TypeScript do zero, React com TypeScript, generics, unions e narrowing, hooks, formulário acessível em React, Testing Library, TypeScript online | Curso grátis de TypeScript e React · Armadillo.ts |
| Firefly.ino | curso de Arduino grátis | eletrônica do zero, Arduino para iniciantes, lei de Ohm, ESP32 e IoT, curso de eletrônica grátis | Curso de Arduino e eletrônica grátis, jogando · Firefly.ino |
| Falcon.cloud | curso de computação em nuvem grátis | cloud computing para iniciantes, IaaS PaaS SaaS, alta disponibilidade, zonas e regiões, autoscaling, teorema CAP, SLO e orçamento de erros, RPO e RTO, FinOps | Curso de computação em nuvem grátis, jogando, do zero · Falcon.cloud |
| Orca.ml | curso de MLOps grátis | curso de LLMOps grátis, MLOps para iniciantes, colocar modelo em produção, monitoramento de modelos, data drift, deploy canary, avaliação de LLM, RAG em produção, model registry, feature store | Curso de MLOps e LLMOps grátis · Orca.ml |
| Capybara.digital | curso de informática básica grátis | inclusão digital, informática para idosos, aprender a usar o computador, como usar e-mail, como criar senha forte, gov.br passo a passo, como identificar golpe no WhatsApp, Pix com segurança, como usar o celular, curso de informática online | Curso de informática básica grátis, do zero · Capybara.digital |
| Chameleon.product | curso de gestão de produto grátis | curso de product management grátis, product discovery, entrevista com cliente, North Star, priorização RICE, MVP, teste A/B e tamanho de amostra, roadmap Agora/Depois/Mais tarde, CAC LTV e payback, curso de PM online | Curso de gestão de produto grátis, jogando · Chameleon.product |
| Lynx.ai | curso de IA no trabalho grátis | como usar IA no trabalho, curso de prompt grátis, engenharia de prompt para iniciantes, como checar resposta do ChatGPT, alucinação de IA, IA e LGPD, dados pessoais e IA, agentes de IA com supervisão humana, uso responsável de IA, curso de IA generativa online | Curso de uso crítico de IA no trabalho grátis, jogando · Lynx.ai |
| Bat.a11y | curso de acessibilidade digital grátis | acessibilidade web, WCAG 2.2 em português, HTML semântico, ARIA, contraste de cores, navegação por teclado, texto alternativo, leitor de tela, NVDA, axe-core, eMAG, Lei Brasileira de Inclusão | Curso grátis de acessibilidade digital · Bat.a11y |
| Otter.ops | curso de gestão de projetos grátis | curso de gestão de processos grátis, gerenciamento de projetos para iniciantes, EAP, caminho crítico, PERT, gestão de riscos, Scrum e Kanban, Lean e desperdícios, BPMN, teoria das restrições, valor agregado, curso de PMO online | Curso de gestão de projetos grátis, do zero · Otter.ops |
| Bear.price | curso de precificação grátis | como calcular preço de venda, precificação para confeitaria, ficha técnica de bolo, quanto cobrar por bolo de pote, margem de lucro, markup, ponto de equilíbrio, custo fixo e variável, preço de artesanato | Curso de precificação grátis, do zero · Bear.price |
| Sloth.invest | curso de investimentos grátis | como começar a investir, investimentos para iniciantes, reserva de emergência, juros compostos, renda fixa e renda variável, Tesouro Direto, CDB, marcação a mercado, ETF, diversificação, taxa de administração, imposto de renda sobre investimentos, golpes financeiros | Curso de investimentos grátis, do zero · Sloth.invest |
| Hedgehog.risk | curso de seguros e golpes grátis | golpe do Pix, MED, como recuperar dinheiro do Pix, pirâmide financeira, falso funcionário do banco, como ler apólice de seguro, franquia, seguro de vida e residencial, reserva de emergência, matriz de riscos, gestão de riscos pessoal, plano de continuidade, cópia de segurança | Curso grátis de riscos, seguros e golpes · Hedgehog.risk |
| Collie.dev | curso de programar com IA grátis | programar com agentes de IA, como revisar código gerado por IA, AGENTS.md, como escrever tarefa para agente de código, testes para código de IA, prompt injection, vibe coding com segurança, revisão de diff, curso de engenharia de software com IA | Curso de programação com agentes de IA, grátis · Collie.dev |
| Eel.grid | curso de energia elétrica grátis | como calcular consumo de energia, entender a conta de luz, energia solar para iniciantes, Fio B, bateria residencial, disjuntor e DR, microrrede, redes elétricas inteligentes, curso de energia solar online | Curso de energia elétrica grátis, do zero · Eel.grid |
| Starling.vec | curso de banco de dados vetorial grátis | o que é banco de dados vetorial, embeddings, busca semântica, busca por similaridade, distância de cosseno, pgvector, HNSW, IVF, quantização de vetores, RAG | Curso de banco de dados vetorial grátis · Starling.vec |
| Honeybee.auto | curso de automação de processos grátis | automação sem código, no-code e low-code, RPA, webhooks, integração por API, n8n Zapier Make conceitos, mapeamento de processos, ROI de automação, idempotência | Curso de automação de processos grátis, sem programar · Honeybee.auto |
| Cat.q | curso de computação quântica grátis | computação quântica para iniciantes, o que é qubit, superposição, interferência, emaranhamento, Qiskit em português, algoritmo de Grover, algoritmo de Shor, criptografia pós-quântica, ML-KEM | Curso de computação quântica grátis, do zero · Cat.q |
| Platypus.bio | curso de bioinformática grátis | bioinformática para iniciantes, DNA com Python, Biopython, FASTA e FASTQ, alinhamento de sequências, Needleman-Wunsch, Smith-Waterman, BLAST, árvore filogenética, variantes genéticas, expressão gênica | Curso de bioinformática grátis, do zero · Platypus.bio |
| Peacock.r | curso de R grátis | linguagem R para iniciantes, R para análise de dados, dplyr, tidyr, tidyverse em português, ggplot2, como fazer gráfico em R, importar CSV no R, regressão linear no R, Quarto, R ou Python | Curso de R grátis para análise de dados, do zero · Peacock.r |
| Pangolin.db | curso de NoSQL grátis | bancos de dados NoSQL para iniciantes, MongoDB em português, modelagem de documentos, índices e aggregation, Redis e cache, Cassandra e chave de partição, Neo4j e Cypher, teorema CAP, SQL ou NoSQL | Curso de NoSQL grátis: MongoDB, Redis, Cassandra e Neo4j · Pangolin.db |
| Groundhog.cast | curso de séries temporais grátis | previsão de demanda com Python, previsão de vendas, Holt-Winters, suavização exponencial, ARIMA e SARIMA em Python, Prophet, LightGBM para séries temporais, MASE, validação de séries temporais, statsmodels | Curso grátis de séries temporais em Python · Groundhog.cast |
| Lyrebird.nlp | curso de NLP grátis | processamento de linguagem natural em português, text mining com Python, TF-IDF, análise de sentimento em Python, scikit-learn para textos, NLTK em português, NER, LDA, Word2Vec, BERTimbau | Curso de NLP e text mining grátis · Lyrebird.nlp |
| Rat.rl | curso de aprendizado por reforço grátis | reinforcement learning em português, Q-learning com Python, SARSA, multi-armed bandits, Thompson Sampling, equação de Bellman, DQN, PPO, Gymnasium, Stable-Baselines3, MCTS, RLHF | Curso de aprendizado por reforço grátis · Rat.rl |
| Parrot.copy | curso de UX writing grátis | UX writing, textos de interface, microcopy, mensagem de erro, linguagem simples, tom de voz, textos de botão, formulário, design de conteúdo, Política Nacional de Linguagem Simples | Curso de UX writing grátis em quadrinhos · Parrot.copy |
| Magpie.rec | curso de sistemas de recomendação grátis | sistema de recomendação em Python, filtragem colaborativa, Apriori e regras de associação, SVD, ALS, BPR, fatoração de matrizes, similaridade de cosseno, NDCG e recall@k, two-tower, multi-armed bandit, Thompson Sampling, biblioteca Surprise, implicit | Curso de sistemas de recomendação grátis · Magpie.rec |
| Bowerbird.viz | curso de visualização de dados grátis | como escolher o gráfico certo, gráficos que enganam, eixo cortado, storytelling com dados, data visualization, John Snow e o mapa do cólera, margem de erro em gráficos | Curso de visualização de dados grátis, sem programar · Bowerbird.viz |
| Ant.api | curso de back-end grátis | curso de APIs grátis, API REST para iniciantes, HTTP métodos e status, validação de dados, idempotência, autenticação e autorização, filas e webhooks, back-end com JavaScript | Curso de back-end e APIs grátis, do zero · Ant.api |
| Koala.app | curso de Flutter grátis | aprender Flutter do zero, Dart para iniciantes, desenvolvimento mobile grátis, widgets e layout no Flutter, setState e estado, app acessível, curso de Flutter online | Curso de Flutter e Dart grátis, jogando · Koala.app |
| Gecko.test | curso de testes de software grátis | testes de software para iniciantes, como escrever testes unitários, valor-limite e classes de equivalência, mock e stub, teste de mutação, testes de acessibilidade, testes de desempenho, curso de QA online | Curso de testes de software grátis, jogando · Gecko.test |
| Weaver.hub | curso de GitHub grátis | GitHub para iniciantes, o que é commit, como fazer pull request, branch e merge, conflito de merge, README, GitHub Pages, GitHub Actions para iniciantes | Curso de GitHub grátis para iniciantes · Weaver.hub |
| Termite.cicd | curso de DevOps grátis | curso de CI/CD grátis, Docker e Kubernetes para iniciantes, GitHub Actions do zero, Terraform para iniciantes | Curso de DevOps e CI/CD grátis, jogando · Termite.cicd |
| Centipede.chain | curso de blockchain grátis | o que é blockchain, blockchain para iniciantes, como funciona a blockchain, hash e consenso, contrato inteligente, quando usar blockchain | Curso de blockchain grátis, jogando · Centipede.chain |

Os títulos em inglês seguem a mesma ideia ("Free Python course, learn by playing · Coral.py") na versão EN, quando houver URL própria para ela.

## Modelo de dados estruturados `Course`

Cole no `<head>` do jogo, trocando os valores. Use os mesmos textos que aparecem na página: o Google penaliza dados que não batem com o conteúdo.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Course",
  "name": "Curso de Python grátis e jogando · Coral.py",
  "description": "Aprenda Python do zero jogando: 16 mundos, do print a pandas, gráficos e árvore de decisão, com Python de verdade no navegador.",
  "url": "https://yucavalcante.com/coral-py/",
  "inLanguage": ["pt-BR", "en"],
  "isAccessibleForFree": true,
  "educationalLevel": "Iniciante",
  "teaches": ["Python", "pandas", "análise de dados"],
  "image": "https://yucavalcante.com/coral-py/img/og.png",
  "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
  "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
  "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
  "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT20H"},
  "syllabusSections": [
    {"@type": "Syllabus", "name": "Mundo 1: primeiros passos", "description": "print, variáveis e tipos"}
  ]
}
</script>
```

Teste depois de publicar no [Rich Results Test](https://search.google.com/test/rich-results).

## Como saber se está funcionando

No Search Console, em **Desempenho**, filtre pela página do jogo e veja as consultas que trazem gente. Em geral, as primeiras impressões aparecem em algumas semanas; posições boas em buscas disputadas levam meses.
