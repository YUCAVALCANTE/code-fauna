#!/usr/bin/env python3
"""Gera a página /code-fauna/ (index.html) do hub Code Fauna."""
import html, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "index.html"  # uso: python3 ferramentas/gerar_pagina.py

def T(pt, en, tag="p", cls="", attrs=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{html.escape(pt)}" data-en="{html.escape(en)}">{html.escape(pt)}</{tag}>'

# jogo: slug, nome, cor de fundo, cor de destaque, cor do texto, área pt/en, slogan, mascote pt/en, arte pt/en, link
GAMES = [
    ("coral-py", "Coral.py", "#140c28", "#ff5a3c", "#f6efe4", "Python e análise de dados", "Python and data analysis",
     "Learn Python one step at a time.", "cobra-coral", "coral snake", "Pixel Art 8-bit", "8-bit pixel art", "/coral-py/",
     "Do primeiro print a pandas, gráficos e uma árvore de decisão, com Python de verdade no navegador e dados reais.",
     "From your first print to pandas, charts and a decision tree, with real Python in the browser and real data."),
    ("silk-web", "Silk.web", "#2a2046", "#c9b8f2", "#f3eefb", "HTML, CSS e JavaScript", "HTML, CSS and JavaScript",
     "Learn to weave the web.", "aranha", "spider", "Isométrico vetorial 2.5D", "2.5D isometric vector", "/silk-web/",
     "A cidade de Loom perdeu seus fios. Cada linha de código tece um de volta, e os prédios se erguem conforme você aprende.",
     "The city of Loom lost its threads. Every line of code weaves one back, and buildings rise as you learn."),
    ("sepia-lab", "Sepia.lab", "#13233a", "#e9c98f", "#f3ead6", "Lógica, dados e IA", "Logic, data and AI",
     "Think. Discover. Learn.", "sépia", "cuttlefish", "Retrofuturismo científico", "Retro-futuristic science", "/sepia-lab/",
     "No Observatório Nereida, você investiga com a sépia Sepia: formula hipóteses, testa regras, lê dados e questiona uma IA que erra.",
     "At the Nereida Observatory, you investigate alongside Sepia the cuttlefish: form hypotheses, test rules, read data and question an AI that makes mistakes."),
    ("mole-sql", "Mole.sql", "#2b1d10", "#e0a95a", "#f3e6cf", "Bancos de dados e SQL", "Databases and SQL",
     "Dig deeper. Find answers.", "toupeira", "mole", "Ilustração lateral 2D", "2D side view", "/mole-sql/",
     "Numa comunidade subterrânea de câmaras conectadas, você e a toupeira Mole recuperam registros perdidos com SQL de verdade, rodando no navegador.",
     "In an underground community of connected chambers, you and Mole the mole recover lost records with real SQL, running in the browser."),
    ("beaver-flow", "Beaver.flow", "#173a4f", "#7cc0e6", "#eef6fb", "Engenharia de dados", "Data engineering",
     "Build the flow.", "castor", "beaver", "Diorama 3D", "3D diorama", "/beaver-flow/",
     "Ao lado do castor Beaver, você conecta fontes, trata dados em camadas e rastreia falhas até o pipeline entregar números confiáveis. Terminar sem erro não basta: tem que estar certo.",
     "Alongside Beaver the beaver, you connect sources, clean data in layers and trace failures until the pipeline delivers numbers you can trust. Finishing without errors is not enough: it has to be right."),
    ("hermit-rs", "Hermit.rs", "#212833", "#ecc482", "#f5efe6", "Rust e engenharia de software", "Rust and software engineering",
     "Build. Borrow. Master.", "caranguejo-eremita", "hermit crab", "Low-poly 3D industrial", "Industrial low-poly 3D", "/hermit-rs/",
     "Na estação Nacre, você aprende Rust do zero com o caranguejo Hermit: lê programas de verdade, prevê o que o compilador diz e conserta as máquinas.",
     "On Nacre station, you learn Rust from zero with Hermit the crab: read real programs, predict what the compiler says and repair the machines."),
    ("raven-sh", "Raven.sh", "#0c120a", "#a6e07a", "#e3f2d6", "Linux, Git e DevOps", "Linux, Git and DevOps",
     "Command your world.", "corvo", "raven", "Retrocomputação CRT", "CRT retro computing", "/raven-sh/",
     "Com o corvo Raven, você reativa sistemas pelo terminal: inspeciona antes de mudar, versiona com Git, resolve conflitos e publica em simulação, sem tocar no seu computador.",
     "With Raven the raven, you bring systems back through the terminal: inspect before changing, version with Git, resolve conflicts and ship in a simulation, without touching your own computer."),
    ("tern-net", "Tern.net", "#1f5fa8", "#f2c230", "#ffffff", "Redes de computadores", "Computer networks",
     "Everything is connected.", "andorinha-do-mar", "tern", "Minimalismo geométrico", "Geometric minimalism", "/tern-net/",
     "Com a andorinha-do-mar Tern, você acompanha cada mensagem de ilha em ilha: descobre endereços, nomes e rotas, observa o tráfego e encontra, pelas evidências, onde a rede falhou.",
     "With Tern the tern, you follow every message from island to island: discover addresses, names and routes, watch the traffic and find, from the evidence, where the network failed."),
    ("mantis-sec", "Mantis.sec", "#15131c", "#6fe0a0", "#ece8f5", "Segurança cibernética defensiva", "Defensive cybersecurity",
     "Protect what matters.", "louva-a-deus", "mantis", "Cyberpunk neon noir", "Neon noir cyberpunk", "/mantis-sec/",
     "Com o louva-a-deus Mantis, você investiga alertas em casos simulados: separa suspeita de evidência, protege acessos e dados e recupera o serviço depois de um incidente.",
     "With Mantis the mantis, you investigate alerts in simulated cases: tell suspicion from evidence, protect access and data, and restore the service after an incident."),
    ("nautilus-math", "Nautilus.math", "#141a3a", "#e8c46a", "#f3ead2", "Matemática computacional", "Computational mathematics",
     "Discover the patterns of nature.", "náutilo", "nautilus", "Arte generativa", "Generative art", "/nautilus-math/",
     "Com o náutilo Nautilus, você prevê, calcula e justifica: conjuntos, vetores, grafos e otimização, a matemática por trás dos dados e da IA, sem decorar fórmulas.",
     "With Nautilus the nautilus, you predict, calculate and justify: sets, vectors, graphs and optimization, the math behind data and AI, without memorizing formulas."),
    # depois do documento mestre v2.0 (decisão 0011); nº 03 no portfólio oficial (decisão 0013)
    ("finch-stat", "Finch.stat", "#23413a", "#e2b27c", "#f7f4ea", "Estatística", "Statistics",
     "Observe. Question. Infer.", "tentilhão", "finch", "Caderno naturalista", "Naturalist notebook", "/finch-stat/",
     "Na Reserva Avelã, você investiga com o tentilhão Finch: observa a variação, simula o acaso, mede a incerteza e defende conclusões diante do conselho. Estatística do zero, sem programar.",
     "At Avelã Reserve, you investigate alongside Finch the finch: observe variation, simulate chance, measure uncertainty and defend conclusions before the council. Statistics from zero, no coding."),
    # nº 04 no portfólio oficial (decisão 0013); desenvolvido como jogo da trilha 01 (decisão 0014)
    ("bison-sys", "Bison.sys", "#3b2416", "#d9a066", "#f6ebdc", "Arquitetura de computadores", "Computer architecture",
     "Understand the machine.", "bisão", "bison", "Pixel Art 16-bit", "16-bit pixel art", "/bison-sys/",
     "Na Oficina Sílex, você reconstrói a máquina Sílex-8 com o bisão Bison: acende lâmpadas que contam em binário, monta portas lógicas, soma com fios, monta a ALU e programa o processador em assembly. Do zero, sem eletrônica.",
     "At the Sílex Workshop, you rebuild the Sílex-8 machine with Bison the bison: light lamps that count in binary, build logic gates, add with wires, build the ALU and program the processor in assembly. From zero, no electronics."),
    # nº 01 no portfólio oficial (decisão 0013); desenvolvido como jogo da trilha 01 (decisão 0015)
    ("octopus-alg", "Octopus.alg", "#3a1f4a", "#f08fb0", "#fbeef3", "Algoritmos e estruturas de dados", "Algorithms and data structures",
     "Many paths. Better solutions.", "polvo", "octopus", "Arte geométrica topológica", "Topological geometric art", "/octopus-alg/",
     "Do recife à fossa, no arquivo submerso do polvo Octo: passos, custo, vetores, busca, pilhas, hash, ordenação, recursão, árvores, grafos e estratégias, em 12 mundos. Do zero, sem programar.",
     "From reef to trench, in Octo the octopus's sunken archive: steps, cost, arrays, search, stacks, hashing, sorting, recursion, trees, graphs and strategies, in 12 worlds. From zero, no coding."),
    # nº 18 no portfólio oficial; jogável com os 12 mundos desde 23/12/2026
    ("elephant-gov", "Elephant.gov", "#16352a", "#d6a443", "#f1ecdc", "Governança de dados e IA", "Data and AI governance",
     "Build trust in information.", "elefante", "elephant", "Encadernação em couro e ouro", "Gold-tooled leather binding", "/elephant-gov/",
     "No Arquivo Atlas, a elefanta Elephant ajuda você a deixar os números confiáveis: dono e guardião, catálogo e glossário, regras de qualidade, dados mestres, linhagem, LGPD, controle de acesso e a governança dos modelos de IA. São 12 mundos, 36 casos e um projeto final, do zero.",
     "In the Atlas Archive, Elephant helps you make numbers trustworthy: owners and stewards, catalogue and glossary, quality rules, master data, lineage, privacy law, access control and AI model governance. 12 worlds, 36 cases and a final project, from zero."),
    # nº 22 no portfólio oficial; jogável com os 12 mundos desde 23/12/2026
    ("falcon-cloud", "Falcon.cloud", "#1d3557", "#f2b44a", "#edf3fa", "Cloud e sistemas distribuídos", "Cloud and distributed systems",
     "Think beyond one machine.", "falcão-peregrino", "peregrine falcon", "Origami de papel dobrado", "Folded-paper origami", "/falcon-cloud/",
     "Com o falcão Falcon, você mantém o Arquipélago Cirrus de pé quando uma ilha inteira cai: modelos de serviço, zonas e regiões, escala, partição e consistência, SLO, backup, incidentes, custo e segurança, em 12 mundos com simulações e um projeto final.",
     "With Falcon the falcon, you keep the Cirrus Archipelago running when a whole island falls: service models, zones and regions, scaling, partitions and consistency, SLOs, backups, incidents, cost and security, in 12 worlds with simulations and a final project."),
    # nº 36 no portfólio oficial; jogável com os 10 mundos desde 23/12/2026
    ("turtle-geo", "Turtle.geo", "#201c17", "#e4704f", "#f4ecde", "Geoespacial com Python", "Geospatial with Python",
     "Read the map. Code the world.", "tartaruga marinha", "sea turtle", "Xilogravura de cordel", "Cordel woodcut", "/turtle-geo/",
     "Com a tartaruga Turtle, você viaja pelo Brasil e imprime um atlas, página por página: coordenadas, distâncias, projeções, camadas, junções espaciais, mapas temáticos, rotas de rio e imagens de satélite. O Python roda de verdade no navegador, em 10 mundos e um projeto final.",
     "With Turtle the sea turtle, you travel through Brazil and print an atlas, page by page: coordinates, distances, projections, layers, spatial joins, thematic maps, river routes and satellite images. Real Python runs in the browser, in 10 worlds and a final project."),
    # nº 15 no portfólio oficial; jogável com os 18 mundos desde 23/12/2026
    ("raccoon-ml", "Raccoon.ml", "#1b2150", "#eaa43a", "#efe6d1", "Machine learning clássico", "Classical machine learning",
     "Learn patterns. Test predictions.", "mão-pelada", "crab-eating raccoon", "Colagem de laboratório", "Lab collage", "/raccoon-ml/",
     "No laboratório da estação Mosaic, o mão-pelada Raccoon ajuda você a separar padrões úteis dos que surgem por acaso: baseline, divisão sem vazamento, regressão, árvores, SVM, Naive Bayes, k-means, PCA, métricas, validação cruzada e pipelines. O Python com scikit-learn roda de verdade no navegador, em 18 mundos e um projeto final.",
     "In the Mosaic Station lab, Raccoon the crab-eating raccoon helps you tell useful patterns from chance ones: baselines, leak-free splits, regression, trees, SVMs, Naive Bayes, k-means, PCA, metrics, cross-validation and pipelines. Real Python with scikit-learn runs in the browser, in 18 worlds and a final project."),
    # nº 16 no portfólio oficial; jogável com os 18 mundos desde 23/12/2026
    ("axolotl-dl", "Axolotl.dl", "#231a45", "#5fe0e6", "#efeafd", "Deep learning", "Deep learning",
     "Build networks. Understand learning.", "axolote", "axolotl", "Vidro de maçarico sob luz negra", "Lampworked glass under black light", "/axolotl-dl/",
     "No laboratório Synapse, uma rede neural de vidro parou de aprender. Com o axolote Axolotl, você conserta a rede peça por peça: tensores, neurônios, gradientes, backpropagation, convoluções, atenção e transformers, treinando redes de verdade no navegador, em 18 mundos e um projeto final.",
     "In the Synapse lab, a glass neural network stopped learning. With Axolotl the axolotl, you fix it piece by piece: tensors, neurons, gradients, backpropagation, convolutions, attention and transformers, training real networks in the browser, in 18 worlds and a final project."),
    # nº 23 no portfólio oficial; jogável com os 18 mundos desde 23/12/2026
    ("firefly-ino", "Firefly.ino", "#102a1c", "#e8f060", "#eef7e6", "Eletrônica e Arduino", "Electronics and Arduino",
     "Code the physical world.", "vaga-lume", "firefly", "Diorama de papel recortado", "Paper-cut diorama", "/firefly-ino/",
     "Na mata atlântica à noite, a vaga-lume Firefly ajuda você a reacender a floresta: tensão e corrente, a lei de Ohm, o primeiro LED, sinais, PWM, sensores, motores, telas, I2C, ESP32, MQTT e baixo consumo, com circuitos simulados. São 18 mundos e 36 lições, do zero.",
     "In the Atlantic Forest at night, Firefly helps you relight the woods: voltage and current, Ohm's law, the first LED, signals, PWM, sensors, motors, displays, I2C, ESP32, MQTT and low power, with simulated circuits. 18 worlds and 36 lessons, from zero."),
    # nº 40 no portfólio oficial (decisão 0032); jogável com os 14 mundos desde 23/12/2026
    ("termite-cicd", "Termite.cicd", "#2b1a13", "#efb02e", "#f7ead6", "DevOps e CI/CD", "DevOps and CI/CD",
     "Build. Test. Deploy. Repeat.", "cupim", "termite", "Diorama industrial isométrico", "Isometric industrial diorama", "/termite-cicd/",
     "Dentro de um cupinzeiro do Cerrado, você e o cupim Termite constroem a esteira que leva cada mudança até as pessoas: build, testes, contêineres, publicação aos poucos, Kubernetes, Terraform, alertas, rollback e segurança. São 14 mundos e um projeto final, do zero e em simulação.",
     "Inside a termite mound in the Brazilian Cerrado, you and Termite build the line that carries each change to people: builds, tests, containers, gradual releases, Kubernetes, Terraform, alerts, rollback and security. 14 worlds and a final project, from zero and fully simulated."),
]
# Studio Experiences: experiências especiais, fora das trilhas e da numeração dos jogos da coleção (decisão 0008)
STUDIO = [
    ("morpho-ux", "Morpho.ux", "#18304e", "#18a6c5", "#faf9f5", "Design de interfaces e experiência (UI/UX)", "Interface and experience design (UI/UX)",
     "Design interfaces. Test experiences.", "borboleta-azul", "blue morpho butterfly", "Ilustração editorial modular", "Modular editorial illustration", "/morpho-ux/",
     "No Atelier Iris, você investiga necessidades, desenha interfaces, testa protótipos e melhora a experiência com base em evidências. Sem exigir código.",
     "At Atelier Iris, you research needs, design interfaces, test prototypes and improve the experience based on evidence. No code required."),
    # nº 27 no portfólio oficial; desenvolvido a partir da decisão 0017
    ("fox-fin", "Fox.fin", "#1f4d3f", "#e08a4e", "#f8f3e6", "Modelagem financeira e Excel", "Financial modelling and Excel",
     "Model. Forecast. Decide.", "raposa", "fox", "Editorial financeiro", "Financial editorial", "/fox-fin/",
     "No Instituto Meridian, você monta planilhas que se explicam com a raposa Fox: fórmulas auditáveis, juros compostos, VPL, TIR e inflação, até defender um modelo diante do comitê.",
     "At the Meridian Institute, you build spreadsheets that explain themselves with Fox the fox: auditable formulas, compound interest, NPV, IRR and inflation, up to defending a model before the committee."),
    # nº 25 no portfólio oficial; desenvolvido como Studio (decisão 0023)
    ("owl-bi", "Owl.bi", "#1a2033", "#e6b347", "#f4ead6", "Business Intelligence e modelagem de dados", "Business Intelligence and data modeling",
     "See beyond the numbers.", "coruja", "owl", "Infografia editorial", "Editorial infographics", "/owl-bi/",
     "No Observatório Mercúrio, a coruja Owl ensina a perguntar antes de calcular: árvore de métricas, chaves e duplicatas, modelo estrela montado como uma constelação, medidas e DAX, inteligência de tempo, painéis honestos, preço, volume e mix, previsão, storytelling e governança, até o projeto final. Do zero, para Power BI, Looker e Tableau.",
     "At the Mercury Observatory, Owl the owl teaches you to ask before you calculate: metric trees, keys and duplicates, a star schema built like a constellation, measures and DAX, time intelligence, honest dashboards, price, volume and mix, forecasting, storytelling and governance, up to the final project. From zero, for Power BI, Looker and Tableau."),
    # nº 29 no portfólio oficial; desenvolvido como Studio (decisão 0022)
    ("squirrel-sheet", "Squirrel.sheet", "#23412f", "#e8875a", "#f6f0e1", "Planilhas (Excel e Google Planilhas)", "Spreadsheets (Excel and Google Sheets)",
     "Organize. Calculate. Discover.", "esquilo", "squirrel", "Papel quadriculado editorial", "Editorial graph paper", "/squirrel-sheet/",
     "No armazém da esquilo Hazel, você monta planilhas de verdade, do zero ao projeto final: fórmulas e o cifrão, SE, SOMASES, PROCX, matrizes dinâmicas, tabela dinâmica, gráficos honestos, Power Query, auditoria e automação. Para Excel e Google Planilhas.",
     "In Hazel the squirrel's storehouse, you build real spreadsheets, from zero to the final project: formulas and the dollar sign, IF, SUMIFS, XLOOKUP, dynamic arrays, pivot tables, honest charts, Power Query, auditing and automation. For Excel and Google Sheets."),
    # nº 33 no portfólio oficial; desenvolvido a partir da decisão 0016
    ("penguin-money", "Penguin.money", "#14324a", "#e8a33d", "#eef5f8", "Educação financeira", "Financial literacy",
     "Understand money. Build your future.", "pinguim", "penguin", "Simulação de vida editorial", "Editorial life sim", "/penguin-money/",
     "No Porto Austral, o pinguim Penguin ajuda você a montar um orçamento, criar uma reserva, entender juros, sair das dívidas, se proteger de golpes, comparar investimentos, entender impostos e planejar a aposentadoria. São 14 mundos e um projeto final. Do zero, sem aconselhamento de investimento.",
     "In Porto Austral, Penguin the penguin helps you build a budget, set up an emergency fund, understand interest, get out of debt, spot scams, compare investments, understand taxes and plan for retirement. 14 worlds and a final project. From zero, with no investment advice."),
    # nº 39 no portfólio oficial (decisão 0031); jogável com os 10 mundos desde 23/12/2026
    ("centipede-chain", "Centipede.chain", "#10285a", "#a9cdf2", "#f2f6fc", "Blockchain e registros distribuídos", "Blockchain and distributed ledgers",
     "Every link remembers.", "centopeia", "centipede", "Painel de azulejos azuis e brancos", "Blue and white tile panel", "/centipede-chain/",
     "Em Vila Azulejo, a centopeia Centipede guarda a história da vila em peças de azulejo, e cada peça leva a marca da anterior. Você aprende o que uma blockchain garante e o que não garante: registros, hash, blocos, rede, consenso, carteiras, contratos e casos reais no Brasil e no mundo. São 10 mundos, sem programar e sem dinheiro de verdade.",
     "In Tile Village, Centipede keeps the village's history in tiles, and each tile carries the mark of the one before. You learn what a blockchain guarantees and what it doesn't: ledgers, hashes, blocks, networks, consensus, wallets, contracts and real cases in Brazil and abroad. 10 worlds, no coding and no real money."),
]
# Jogos futuros: só o GDD conceitual, sem página nem ementa (decisão 0012). Cartões pequenos, sem link, fora da numeração.
# slug, nome, cor de fundo, cor de destaque, cor do texto, área pt/en, slogan, mascote pt/en, resumo pt/en
FUTUROS = [
    ("ant-api", "Ant.api", "#2e2a1c", "#e7b04a", "#f6eedb", "Back-end e APIs", "Back-end and APIs",
     "Small requests. Powerful systems.", "formiga", "ant",
     "Requisições, contratos, validação, autenticação e filas, levando cada pedido da colônia até uma resposta confiável.",
     "Requests, contracts, validation, authentication and queues, taking every colony order to a reliable response."),
    ("gecko-test", "Gecko.test", "#163a2e", "#8fe08a", "#ecf8ea", "Qualidade e testes de software", "Software quality and testing",
     "Find it. Fix it. Prove it.", "lagartixa", "gecko",
     "Reproduzir a falha, escrever o teste certo e provar que a correção resolve, do caso-limite à automação.",
     "Reproduce the bug, write the right test and prove the fix works, from edge cases to automation."),
    ("orca-ml", "Orca.ml", "#0f2a3d", "#7fd0e8", "#e9f5fa", "Engenharia de IA, MLOps e LLMOps", "AI engineering, MLOps and LLMOps",
     "From models to production.", "orca", "orca",
     "Dados, experimentos, versões e monitoramento, para levar modelos e LLMs à produção sem perder a confiança.",
     "Data, experiments, versions and monitoring, to take models and LLMs to production without losing trust."),
    ("chameleon-product", "Chameleon.product", "#24204a", "#7ad0b8", "#f4f1ff", "Gestão de produtos digitais", "Digital product management",
     "Discover. Build. Adapt.", "camaleão", "chameleon",
     "Descoberta, mercado, priorização e experimentos, para decidir o que construir antes de construir.",
     "Discovery, market, prioritization and experiments, to decide what to build before building it."),
    ("heron-arch", "Heron.arch", "#123c44", "#f1e6c8", "#eef5f4", "Arquitetura de software", "Software architecture",
     "Design systems that last.", "garça", "heron",
     "Modularidade, padrões, DDD, serviços e ADRs, pesando o custo de cada escolha numa cidade que cresce.",
     "Modularity, patterns, DDD, services and ADRs, weighing the cost of each choice in a growing city."),
    ("koala-app", "Koala.app", "#17305a", "#ff8a6b", "#eef3fb", "Desenvolvimento mobile", "Mobile development",
     "Create for a mobile world.", "coala", "koala",
     "De uma tela estática a um app com estado, navegação, dados e acessibilidade, com Flutter e Dart.",
     "From a static screen to an app with state, navigation, data and accessibility, using Flutter and Dart."),
    ("capybara-digital", "Capybara.digital", "#2f3a2e", "#e08a5f", "#f3efe4", "Letramento digital", "Digital literacy",
     "Everyone belongs in the digital world.", "capivara", "capybara",
     "Arquivos, e-mail, serviços públicos, golpes e IA no dia a dia, para quem está começando com tecnologia.",
     "Files, email, public services, scams and everyday AI, for people just getting started with technology."),
    ("honeybee-auto", "Honeybee.auto", "#2a2622", "#f2b233", "#f7efdf", "Automação de processos", "Process automation",
     "Work smarter, together.", "abelha", "bee",
     "Gatilhos, regras, APIs e RPA, redesenhando o processo antes de automatizar e medindo o ganho.",
     "Triggers, rules, APIs and RPA, redesigning the process before automating it and measuring the gain."),
    ("lynx-ai", "Lynx.ai", "#1a1d3d", "#c3a6f2", "#f1edfb", "Uso crítico de IA", "Critical use of AI",
     "Think with AI. Decide for yourself.", "lince", "lynx",
     "Briefing, prompt, contexto, verificação e privacidade, usando IA no trabalho sem abrir mão do julgamento.",
     "Briefs, prompts, context, verification and privacy, using AI at work without giving up your own judgment."),
    ("otter-ops", "Otter.ops", "#163a5c", "#f5c842", "#eef4fa", "Gestão de projetos e operações", "Project and operations management",
     "Plan. Improve. Deliver.", "lontra", "otter",
     "Escopo, cronograma, riscos, ágil e lean, para entregar no prazo lidando com atrasos e gargalos.",
     "Scope, schedule, risk, agile and lean, to deliver on time while dealing with delays and bottlenecks."),
    # jogos que entraram com a decisão 0031 (só o GDD por enquanto, sem repositório nem ementa)
    ("weaver-hub", "Weaver.hub", "#2b2418", "#d9a55b", "#f5ecd9", "GitHub, versionamento e colaboração", "GitHub, version control and collaboration",
     "Build together.", "pássaro tecelão", "weaver bird",
     "Issues, pull requests, revisão de código, Pages e Actions, tecendo um ninho coletivo em que cada contribuição é rastreável e respeitosa.",
     "Issues, pull requests, code review, Pages and Actions, weaving a shared nest where every contribution is traceable and respectful."),
    ("armadillo-ts", "Armadillo.ts", "#1b2440", "#e8b04a", "#f3f0fa", "TypeScript e React", "TypeScript and React",
     "Shape it. Trust it.", "tatu-bola", "three-banded armadillo",
     "Tipos, interfaces, genéricos e componentes React, encaixando cada peça do vitral só quando o contrato combina.",
     "Types, interfaces, generics and React components, fitting each piece of stained glass only when the contract matches."),
    ("meerkat-bot", "Meerkat.bot", "#2a1f3a", "#ff9a52", "#fbf0e4", "Aplicações de IA, RAG e agentes", "AI applications, RAG and agents",
     "Build it. Watch it.", "suricato", "meerkat",
     "Contexto, recuperação de documentos, ferramentas e agentes, montando assistentes de IA confiáveis num simulador seguro.",
     "Context, document retrieval, tools and agents, building trustworthy AI assistants in a safe simulator."),
    ("bowerbird-viz", "Bowerbird.viz", "#1d2a4a", "#f2b84b", "#f3f0e6", "Visualização de dados", "Data visualization",
     "See it. Show it. Mean it.", "bowerbird", "bowerbird",
     "Escolher forma, escala e cor para responder a uma pergunta, e desmontar gráficos que enganam, sem depender de ferramenta.",
     "Choosing shape, scale and colour to answer a question, and taking apart misleading charts, without relying on any tool."),
]

# Categoria no portfólio de 40 jogos (decisões 0012, 0031 e 0032): os demais futuros são Core Learning Games
FUTUROS_STUDIO = {"chameleon-product", "fox-fin", "lynx-ai", "honeybee-auto", "capybara-digital", "otter-ops", "penguin-money", "bowerbird-viz"}

# Jogos só com GDD que já têm o site da ementa no próprio repositório, em yucavalcante.com/<slug>/ (decisão 0019, revisada)
SITE_PROPRIO = {"ant-api", "gecko-test", "heron-arch", "koala-app", "orca-ml",
                "chameleon-product", "lynx-ai", "honeybee-auto", "capybara-digital", "otter-ops",
                "weaver-hub", "armadillo-ts", "meerkat-bot", "bowerbird-viz"}

# Jogos do portfólio que por enquanto só têm o GDD, sem repositório nem ementa (decisão 0031): pôster "Em breve", sem link
SO_GDD = set()

# Estilo visual de cada jogo futuro (o mesmo da tabela do README), para o campo "Arte" do pôster
ESTILO_FUT = {
    "ant-api": ("Ilustração em corte transversal", "Cross-section illustration"),
    "gecko-test": ("Ilustração editorial de laboratório", "Editorial lab illustration"),
    "heron-arch": ("Blueprint e arquitetura modular", "Blueprint and modular architecture"),
    "koala-app": ("Formas modulares de interfaces mobile", "Modular mobile interface shapes"),
    "orca-ml": ("Ficção científica marítima holográfica", "Holographic maritime sci-fi"),
    "owl-bi": ("Infografia editorial", "Editorial infographics"),
    "chameleon-product": ("Colagem editorial", "Editorial collage"),
    "lynx-ai": ("Estúdio editorial futurista", "Futuristic editorial studio"),
    "honeybee-auto": ("Colmeia hexagonal e fluxogramas", "Hexagonal hive and flowcharts"),
    "capybara-digital": ("Cozy game brasileiro", "Brazilian cozy game"),
    "otter-ops": ("Dioramas de operações", "Operations dioramas"),
    "weaver-hub": ("Stop motion de palha, fibras e barro", "Straw, fibre and clay stop motion"),
    "armadillo-ts": ("Vitral artesanal", "Handcrafted stained glass"),
    "meerkat-bot": ("Serigrafia em camadas", "Layered screen printing"),
    "bowerbird-viz": ("Objetos reais fotografados de cima", "Real objects photographed from above"),
}

def pfut(f):
    """Pôster de um jogo futuro que já tem o site da ementa: mesma ficha dos outros, com "Ver ementa"."""
    slug, name, bg, acc, ink, apt, aen, slogan, mpt, men, rpt, ren = f
    ept, een = ESTILO_FUT.get(slug, ("Em definição", "To be defined"))
    return (slug, name, bg, acc, ink, apt, aen, slogan, mpt, men, ept, een, None, rpt, ren)

def ver_ementa(slug, name):
    """Link "Ver ementa" para o site do jogo (só para quem já tem o site próprio)."""
    if slug not in SITE_PROPRIO:
        return ""
    return f'<a class="ver-ementa" href="/{slug}/">{T("Ver ementa", "See syllabus", "span")}<span class="so-leitor"> {name}</span> <span aria-hidden="true">→</span></a>'

def futuro(g):
    slug, name, bg, acc, ink, apt, aen, slogan, mpt, men, rpt, ren = g
    return f'''        <li class="futuro" id="{slug}" style="--bg:{bg};--acc:{acc};--ink:{ink}">
          <img src="img/jogos/futuros/{slug}.svg" alt="" title="{html.escape(mpt)}" width="48" height="48" loading="lazy">
          <div>
            <h4>{name}</h4>
            <p class="slogan" lang="en">{slogan}</p>
            {T(rpt, ren, "p", "resumo")}
            {T(apt, aen, "p", "tags")}
            {ver_ementa(slug, name)}
          </div>
        </li>'''

G = {g[0]: g for g in GAMES + STUDIO}
# Jogos futuros nas trilhas: mesmo formato das tuplas dos jogos, sem link (só o GDD por enquanto)
FUT = {f[0] for f in FUTUROS}
for f in FUTUROS:
    G[f[0]] = (f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[7], f[8], f[9], "", "", None, f[10], f[11])
# Portfólio oficial (decisões 0013, 0031 e 0032): 40 jogos = 28 Core Learning Games em 6 trilhas + 12 Studio Experiences.
# Os 33 primeiros mantêm o número (01–23 Core, 24–33 Studio); os que entraram depois continuam a contagem (34–40).
PORTFOLIO = ["octopus-alg", "nautilus-math", "finch-stat", "bison-sys",
             "coral-py", "silk-web", "hermit-rs", "ant-api", "gecko-test", "heron-arch", "koala-app",
             "sepia-lab", "mole-sql", "beaver-flow", "raccoon-ml", "axolotl-dl", "orca-ml", "elephant-gov",
             "raven-sh", "tern-net", "mantis-sec", "falcon-cloud",
             "firefly-ino",
             "morpho-ux", "owl-bi", "chameleon-product", "fox-fin", "lynx-ai", "squirrel-sheet", "honeybee-auto", "capybara-digital", "otter-ops", "penguin-money",
             "weaver-hub", "armadillo-ts", "turtle-geo", "meerkat-bot",
             "bowerbird-viz", "centipede-chain", "termite-cicd"]
NUM = {sl: k + 1 for k, sl in enumerate(PORTFOLIO)}
STUDIO_ALL = [sl for sl in PORTFOLIO if sl in {g[0] for g in STUDIO} | FUTUROS_STUDIO]
N_CORE, N_STUDIO = len(PORTFOLIO) - len(STUDIO_ALL), len(STUDIO_ALL)
STUDIO_FUT = {sl for sl in STUDIO_ALL if sl not in {g[0] for g in STUDIO}}
GAMES.sort(key=lambda g: NUM[g[0]])
def icone(sl):
    return f"img/jogos/futuros/{sl}.svg" if sl in FUT else f"img/jogos/{sl}.svg"
# ilustração extra no pôster grande do jogo (gerada por ferramentas/gerar_gravura_<jogo>.py)
ART = {"coral-py": "img/jogos/arte/coral-py-gravura.svg", "silk-web": "img/jogos/arte/silk-web-gravura.svg", "sepia-lab": "img/jogos/arte/sepia-lab-gravura.svg", "hermit-rs": "img/jogos/arte/hermit-rs-gravura.svg", "morpho-ux": "img/jogos/arte/morpho-ux-gravura.svg", "nautilus-math": "img/jogos/arte/nautilus-math-gravura.svg", "octopus-alg": "img/jogos/arte/octopus-alg-gravura.svg"}
ART_TAM = {"sepia-lab": (400, 240), "hermit-rs": (400, 300), "morpho-ux": (680, 520), "nautilus-math": (272, 242), "octopus-alg": (336, 292)}
# Gravuras dos demais jogos (cada uma gerada por ferramentas/gerar_gravura_<jogo>.py, com ferramentas/gravura_base.py)
for _s, _t in {"mole-sql": (340, 210), "beaver-flow": (340, 240), "raven-sh": (340, 230),
               "tern-net": (340, 230), "mantis-sec": (330, 230),
               "finch-stat": (340, 230), "bison-sys": (360, 250),
               "fox-fin": (340, 260), "penguin-money": (320, 280), "squirrel-sheet": (300, 260),
               "ant-api": (340, 220), "gecko-test": (340, 230), "heron-arch": (340, 240), "koala-app": (320, 250),
               "raccoon-ml": (330, 250), "axolotl-dl": (340, 220), "orca-ml": (350, 220), "elephant-gov": (350, 240),
               "falcon-cloud": (330, 250), "firefly-ino": (330, 240), "owl-bi": (320, 250), "chameleon-product": (340, 240),
               "lynx-ai": (320, 250), "honeybee-auto": (330, 240), "capybara-digital": (340, 230), "otter-ops": (340, 230),
               "weaver-hub": (340, 258), "armadillo-ts": (340, 230), "turtle-geo": (350, 230), "meerkat-bot": (320, 250),
               "bowerbird-viz": (340, 230), "centipede-chain": (340, 230), "termite-cicd": (340, 240)}.items():
    ART[_s] = f"img/jogos/arte/{_s}-gravura.svg"
    ART_TAM[_s] = _t

# Jogos que ainda não são jogáveis, mas já têm site próprio com a ementa (yucavalcante.com/<repo>/)
EMENTA = {s: f"/{s}/" for s in ("morpho-ux",)}

LIVE = [g for g in GAMES if g[12]]
EMENTA_CORE = [g for g in GAMES if not g[12] and g[0] in EMENTA]
# futuros que estão no portfólio e ainda não começaram: com site da ementa ("Ver ementa") ou só com o GDD ("Em breve")
_FUT_VIS = [f for f in FUTUROS if f[0] in SITE_PROPRIO or f[0] in SO_GDD]
FUT_CORE = sorted((pfut(f) for f in _FUT_VIS if f[0] not in FUTUROS_STUDIO), key=lambda g: NUM[g[0]])
FUT_STUDIO = sorted((pfut(f) for f in _FUT_VIS if f[0] in FUTUROS_STUDIO), key=lambda g: NUM[g[0]])
LIVE_STUDIO = [g for g in STUDIO if g[12]]
# Studio: os que estão no ar primeiro, depois os que já têm ementa, dois por linha (pedido do usuário, 13/12)
STUDIO_GRADE = sorted(STUDIO, key=lambda g: NUM[g[0]]) + FUT_STUDIO
# Coleção: jogos das trilhas que ainda não são jogáveis, todos com site da ementa, em pôster grande, dois por linha
EMENTA_GRADE = sorted([g for g in GAMES if not g[12]] + FUT_CORE, key=lambda g: NUM[g[0]])  # jogos jogáveis: pôsteres grandes; com número ímpar, o último ocupa a linha toda

def poster(i, g, big=False, wide=False, no=None):
    slug, name, bg, acc, ink, apt, aen, slogan, mpt, men, artpt, arten, href, dpt, den = g
    live = href is not None
    site = (EMENTA.get(slug) or (f"/{slug}/" if slug in SITE_PROPRIO else None)) if not live else None
    status = (T("Jogar agora", "Play now", "span", "pill live") if live
              else T("Ementa no ar", "Syllabus live", "span", "pill ementa") if site
              else T("Em breve", "Coming soon", "span", "pill"))
    desc = T(dpt, den, "p", "desc") if dpt else ""
    cta = (f'<a class="cta" href="{href}">' + T("Jogar", "Play", "span") + ' <span aria-hidden="true">→</span></a>'
           f'<a class="cta ghost" href="https://github.com/YUCAVALCANTE/{slug}">GitHub</a>') if live else (
           (f'<a class="cta" href="{site}">' + T("Ver ementa", "See syllabus", "span") + ' <span aria-hidden="true">→</span></a>'
            f'<a class="cta ghost" href="https://github.com/YUCAVALCANTE/{slug}">GitHub</a>') if site else "")
    cls = ("poster big wide" if wide else "poster big") if big else "poster"
    aw, ah = ART_TAM.get(slug, (400, 420))
    art = f'\n        <img class="art art-{slug}" src="{ART[slug]}" alt="" width="{aw}" height="{ah}" loading="lazy">' if slug in ART else ""
    return f'''      <article class="{cls}" id="{slug}" style="--bg:{bg};--acc:{acc};--ink:{ink}">
        <div class="poster-top"><span class="no">{no or f"Nº {i:02d}"}</span>{status}</div>{art}
        <img class="icon" src="{icone(slug)}" alt="" width="64" height="64" loading="lazy">
        <h3>{name.replace(".", "<wbr>.")}</h3>
        <p class="slogan" lang="en">{slogan}</p>
        {desc}
        <dl class="meta">
          <div>{T("Aprende", "Learn", "dt")}{T(apt, aen, "dd")}</div>
          <div>{T("Mascote", "Mascot", "dt")}{T(mpt, men, "dd")}</div>
          <div>{T("Arte", "Art", "dt")}{T(artpt, arten, "dd")}</div>
        </dl>
        <div class="poster-actions">{cta}</div>
      </article>'''

def _lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def _contraste(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True); return (la + .05) / (lb + .05)
def selo_jogar(c, bg):
    """Cores do selo "jogar" com contraste AA (4,5:1): fundo = acento do jogo (clareado se preciso), texto = fundo do jogo ou quase preto."""
    fundo = c
    for _ in range(20):
        for tinta in (bg, "#14110d"):
            if _contraste(fundo, tinta) >= 4.5: return fundo, tinta
        r, g_, b = (int(fundo.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        fundo = "#%02x%02x%02x" % tuple(min(255, round(x + (255 - x) * .12)) for x in (r, g_, b))
    return "#faf3e0", "#14110d"

def stop(slugs, k, tid, conj=("ou", "or")):
    items = []
    for j, sl in enumerate(slugs):
        g = G[sl]
        live = g[12] is not None
        st = (T("No ar · clique para jogar", "Live · click to play", "span", "tip-st live") if live
              else T("Ementa no ar · em breve jogável", "Syllabus live · playable soon", "span", "tip-st") if sl in EMENTA
              else T("Futuro · ementa no ar", "Future · syllabus online", "span", "tip-st") if sl in SITE_PROPRIO
              else T("Futuro · por enquanto só o GDD", "Future · only the GDD for now", "span", "tip-st"))
        cls = " live" if live else (" ementa" if sl in EMENTA else " por-vir")
        tip_id = f"tip-{tid}-{k}-{j}"
        items.append(f'''<a class="stop{cls}" href="{g[12] if live else "#" + sl}" style="--c:{g[3]};--bg:{g[2]};--jf:{selo_jogar(g[3], g[2])[0]};--jt:{selo_jogar(g[3], g[2])[1]};--d:{(k * 2 + j) * -1.7:.1f}s" aria-describedby="{tip_id}">
            <span class="bob"><span class="ring"><img src="{icone(sl)}" alt="" width="44" height="44"></span></span>
            <span class="name">{g[1]}</span>{T("jogar", "play", "span", "jogar") if live else ""}
            <span class="tip" role="tooltip" id="{tip_id}"><span class="tip-h"><img src="{icone(sl)}" alt="" width="34" height="34"><span><b><small>Nº {NUM[sl]:02d}</small> {g[1]}</b><em lang="en">{g[7]}</em></span></span>{T(g[5], g[6], "span", "tip-area")}{st}</span>
          </a>''')
    if len(slugs) > 1:
        lab = T("Comece por um", "Start with either", "span", "door-label") if conj[0] == "ou" else T("Comece pelos dois", "Start with both", "span", "door-label")
        return f'<li style="--i:{k}"><div class="pair door">{lab}{"".join(items)}</div></li>'
    return f'<li style="--i:{k}"><div class="pair">{"".join(items)}</div></li>'

TRACKS = [
    ("01", "Fundamentos computacionais", "Computational foundations",
     "A base de tudo: algoritmos, matemática, estatística e como a máquina funciona por dentro.",
     "The ground under everything: algorithms, math, statistics and how the machine works inside.",
     [["octopus-alg"], ["nautilus-math"], ["finch-stat"], ["bison-sys"]], [], "", ""),
    ("02", "Programação", "Programming",
     "Do primeiro script ao app no celular: Python, web, TypeScript, Rust e APIs.",
     "From your first script to a phone app: Python, the web, TypeScript, Rust and APIs.",
     [["coral-py"], ["silk-web"], ["armadillo-ts"], ["hermit-rs"], ["ant-api"], ["koala-app"]], [], "", ""),
    ("03", "Engenharia de software", "Software engineering",
     "Construir junto e com qualidade: colaboração, testes, arquitetura e entrega contínua.",
     "Building together, and building well: collaboration, testing, architecture and continuous delivery.",
     [["weaver-hub"], ["gecko-test"], ["heron-arch"], ["termite-cicd"]], [], "", ""),
    ("04", "Dados", "Data",
     "Perguntar, guardar, mover, mapear e governar dados para decidir com confiança.",
     "Ask, store, move, map and govern data to decide with confidence.",
     [["sepia-lab"], ["mole-sql"], ["beaver-flow"], ["turtle-geo"], ["elephant-gov"]], [], "", ""),
    ("05", "Inteligência artificial", "Artificial intelligence",
     "Do modelo clássico às redes neurais, à produção e a aplicações de IA que dá para confiar.",
     "From classic models to neural networks, production and AI applications you can trust.",
     [["raccoon-ml"], ["axolotl-dl"], ["orca-ml"], ["meerkat-bot"]], ["lynx-ai"], "Combina com", "Pairs with"),
    ("06", "Infraestrutura, segurança e dispositivos", "Infrastructure, security and devices",
     "Do terminal à nuvem e ao circuito: sistemas, redes, defesa e objetos conectados.",
     "From the terminal to the cloud and the circuit board: systems, networks, defense and connected things.",
     [["raven-sh"], ["tern-net"], ["mantis-sec"], ["falcon-cloud"], ["firefly-ino"]], [], "", ""),
]


RESUMO = {
    "01": ("Pensar em passos e no custo de cada um, a matemática por trás de dados e IA (conjuntos, vetores, matrizes, grafos), estatística para lidar com a incerteza e como bits viram um processador.",
           "Thinking in steps and what each one costs, the math behind data and AI (sets, vectors, matrices, graphs), statistics to handle uncertainty and how bits become a processor.",
           "A uma base que serve a todas as outras trilhas: entender por que o código funciona, e não só que funciona.",
           "A foundation for every other track: understanding why code works, not just that it does."),
    "02": ("Programar em Python, construir páginas com HTML, CSS e JavaScript, tipos com TypeScript e interfaces com React, Rust e segurança de memória, APIs e apps para celular.",
           "Programming in Python, building pages with HTML, CSS and JavaScript, types with TypeScript and interfaces with React, Rust and memory safety, APIs and mobile apps.",
           "A escrever software que funciona, do primeiro script a um app no celular.",
           "Writing software that works, from your first script to a phone app."),
    "03": ("Trabalhar em equipe no GitHub (issues, pull requests, revisão), testar e provar que a correção resolve, desenhar a arquitetura e automatizar a entrega com CI/CD.",
           "Working as a team on GitHub (issues, pull requests, review), testing and proving that a fix works, designing the architecture and automating delivery with CI/CD.",
           "A entregar software que dura: revisado, testado, bem desenhado e publicado sem susto.",
           "Shipping software that lasts: reviewed, tested, well designed and released without surprises."),
    "04": ("Formular perguntas e ler dados com senso crítico, consultar bancos com SQL, montar pipelines confiáveis, analisar mapas com Python e governar a qualidade e a privacidade dos dados.",
           "Asking questions and reading data critically, querying databases with SQL, building reliable pipelines, analysing maps with Python and governing data quality and privacy.",
           "A transformar dados brutos em decisões que dá para defender.",
           "Turning raw data into decisions you can stand behind."),
    "05": ("Machine learning clássico e validação, redes neurais e transformers, levar modelos e LLMs à produção e construir assistentes com busca em documentos, ferramentas e agentes.",
           "Classic machine learning and validation, neural networks and transformers, taking models and LLMs to production and building assistants with document search, tools and agents.",
           "A criar IA que funciona fora do laboratório, medindo quando ela acerta e quando não dá para confiar.",
           "Building AI that works outside the lab, measuring when it is right and when it can't be trusted."),
    "06": ("Terminal Linux e Git, como as redes levam cada mensagem, defesa contra ataques e resposta a incidentes, nuvem e sistemas distribuídos, e circuitos, sensores e IoT com Arduino e ESP32.",
           "The Linux terminal and Git, how networks carry every message, defending against attacks and responding to incidents, cloud and distributed systems, and circuits, sensors and IoT with Arduino and ESP32.",
           "A manter serviços no ar, seguros e resilientes, da nuvem até o objeto conectado na sua mesa.",
           "Keeping services up, secure and resilient, from the cloud to the connected object on your desk."),
}
# números por extenso para as contagens calculadas a partir dos dados (até os 28 jogos das trilhas)
NUM_PT = {k + 1: v for k, v in enumerate(['Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze', 'Catorze', 'Quinze', 'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte', 'Vinte e um', 'Vinte e dois', 'Vinte e três', 'Vinte e quatro', 'Vinte e cinco', 'Vinte e seis', 'Vinte e sete', 'Vinte e oito'])}
NUM_EN = {k + 1: v for k, v in enumerate(['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty', 'Twenty-one', 'Twenty-two', 'Twenty-three', 'Twenty-four', 'Twenty-five', 'Twenty-six', 'Twenty-seven', 'Twenty-eight'])}

SCENES = {
"floresta": """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><linearGradient id="fz-mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3c8" stop-opacity="0"/><stop offset="1" stop-color="#cfe3c8" stop-opacity=".10"/></linearGradient></defs>
  <g class="rays"><path d="M760 -20 L840 -20 L620 300 L520 300Z"/><path d="M900 -20 L950 -20 L800 300 L730 300Z"/><path d="M1040 -20 L1070 -20 L980 300 L940 300Z"/></g>
  <g fill="#1b3324">PINES1</g>
  <rect y="190" width="1200" height="110" fill="url(#fz-mist)"/>
  <g fill="#132519">PINES2</g>
</svg>""",
"oceano": """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <g class="caustics" fill="none" stroke="#9fe0f0" stroke-opacity=".10" stroke-width="2"><path d="M0 40 Q150 10 300 40 T600 40 T900 40 T1200 40"/><path d="M0 80 Q150 55 300 80 T600 80 T900 80 T1200 80"/></g>
  <g class="waves">
    <path class="w1" d="M0 200 Q75 185 150 200 T300 200 T450 200 T600 200 T750 200 T900 200 T1050 200 T1200 200 T1350 200 T1500 200 V300 H0Z" fill="#14465c"/>
    <path class="w2" d="M0 230 Q90 214 180 230 T360 230 T540 230 T720 230 T900 230 T1080 230 T1260 230 T1440 230 V300 H0Z" fill="#103a4f"/>
    <path class="w3" d="M0 262 Q100 248 200 262 T400 262 T600 262 T800 262 T1000 262 T1200 262 T1400 262 T1600 262 V300 H0Z" fill="#0b2c3d"/>
  </g>
  <g fill="#0b2c3d"><path d="M1080 300 q-10 -60 6 -110 q6 40 -2 110z"/><path d="M1110 300 q4 -80 -10 -130 q22 50 18 130z"/><path d="M140 300 q-6 -50 8 -90 q4 40 0 90z"/></g>
</svg>""",
"ceu": """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><linearGradient id="au" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6fe0a0" stop-opacity="0"/><stop offset=".4" stop-color="#6fe0a0" stop-opacity=".22"/><stop offset=".7" stop-color="#b48cff" stop-opacity=".18"/><stop offset="1" stop-color="#b48cff" stop-opacity="0"/></linearGradient></defs>
  <path class="aurora" d="M380 120 C520 40 700 150 860 70 S1120 60 1240 20 L1240 70 C1120 110 1000 120 860 130 S520 110 380 170Z" fill="url(#au)"/>
  <g class="stars" fill="#fff6dc">STARS</g>
  <path d="M0 300 L0 240 L120 170 L210 225 L330 140 L450 230 L560 180 L680 250 L800 160 L920 230 L1040 150 L1200 240 L1200 300Z" fill="#1a1d38"/>
  <path d="M0 300 L0 265 L160 215 L300 260 L470 210 L620 268 L790 220 L960 270 L1110 225 L1200 255 L1200 300Z" fill="#12142a"/>
</svg>""",
}
SCENES["campo"] = """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs>
    <radialGradient id="sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd58a" stop-opacity=".95"/><stop offset=".45" stop-color="#f4a86a" stop-opacity=".45"/><stop offset="1" stop-color="#f4a86a" stop-opacity="0"/></radialGradient>
  </defs>
  <circle class="sun-glow" cx="1110" cy="200" r="150" fill="url(#sol)"/>
  <circle cx="1110" cy="200" r="40" fill="#ffd9a0" opacity=".9"/>
  <g class="birds" fill="none" stroke="#3a2340" stroke-width="2" stroke-linecap="round">BIRDS</g>
  <path d="M0 300 L0 215 C150 180 300 205 450 190 S760 160 900 200 S1100 205 1200 185 L1200 300Z" fill="#5a3550"/>
  <path d="M0 300 L0 245 C180 225 360 250 560 232 S900 215 1060 240 S1160 236 1200 230 L1200 300Z" fill="#3f2540"/>
  <g class="grass" stroke="#2b1a2e" stroke-width="2" stroke-linecap="round" fill="none">GRASS</g>
  <path d="M0 300 L0 272 C200 262 420 280 640 268 S1000 262 1200 270 L1200 300Z" fill="#2b1a2e"/>
</svg>"""
SCENES["savana"] = """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs>
    <radialGradient id="sv-sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffd987" stop-opacity=".4"/><stop offset="1" stop-color="#ffd987" stop-opacity="0"/></radialGradient>
    <linearGradient id="sv-hor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9b862" stop-opacity="0"/><stop offset="1" stop-color="#e9b862" stop-opacity=".45"/></linearGradient>
  </defs>
  <rect x="0" y="120" width="1200" height="110" fill="url(#sv-hor)"/>
  <circle class="sun-glow" cx="960" cy="36" r="150" fill="url(#sv-sol)"/>
  <circle cx="960" cy="36" r="22" fill="#fff6d8"/>
  <g class="heat" fill="none" stroke="#fff0c4" stroke-opacity=".14" stroke-width="2">HEAT</g>
  <path d="M0 300 L0 226 C240 220 480 230 720 222 S1000 216 1200 224 L1200 300Z" fill="#a77a34"/>
  FAR
  <g class="perto">ACACIAS</g>
  <g class="so-cel">CEL</g>
  MOUNDS
  <path d="M0 300 L0 256 C220 250 460 262 700 254 S1020 248 1200 256 L1200 300Z" fill="#7d5822"/>
  <g class="grass" stroke="#c99a48" stroke-width="1.6" stroke-linecap="round" fill="none">GRASS</g>
  <path d="M0 300 L0 280 C260 274 520 286 780 278 S1060 274 1200 280 L1200 300Z" fill="#5e4119"/>
</svg>"""
SCENES["circuito"] = """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><radialGradient id="lumen" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e8ff7a" stop-opacity=".35"/><stop offset="1" stop-color="#e8ff7a" stop-opacity="0"/></radialGradient></defs>
  <circle class="lumen-glow" cx="980" cy="120" r="200" fill="url(#lumen)"/>
  <path d="M0 300 L0 250 C120 235 210 255 330 242 S560 228 700 246 S980 232 1200 244 L1200 300Z" fill="#0d1f13"/>
  <g fill="#0a1a10">FERNS</g>
</svg>"""
SCENES["grafico"] = """<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs>
    <pattern id="quad" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#f2c76b" stroke-opacity=".08" stroke-width="1"/></pattern>
    <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2c76b" stop-opacity=".28"/><stop offset="1" stop-color="#f2c76b" stop-opacity="0"/></linearGradient>
  </defs>
  <rect width="1200" height="300" fill="url(#quad)"/>
  
  <path class="eixos" d="M740 196 V288 H1030" fill="none" stroke="#f2c76b" stroke-opacity=".45" stroke-width="1.5"/><g stroke="#f2c76b" stroke-opacity=".3" stroke-width="1"><path d="M736 220 h8 M736 244 h8 M736 268 h8 M820 284 v8 M900 284 v8 M980 284 v8"/></g>
  <path class="curva" d="M760 274 C810 272 840 262 880 258 S950 236 1000 214" fill="none" stroke="#f2c76b" stroke-width="3" stroke-linecap="round" pathLength="1"/>
  <g class="pontos" fill="#f2c76b"><circle cx="760" cy="274" r="5"/><circle cx="880" cy="258" r="5"/><circle cx="1000" cy="214" r="7"/></g>
  <g class="simbolos" fill="#f2c76b" fill-opacity=".22" font-family="Georgia, serif" font-size="34">SIMBOLOS</g>
</svg>"""
import random as _r
_r.seed(7)
def _pines(n, ybase, hmin, hmax, xs):
    out = []
    for i in range(n):
        x = xs[0] + (xs[1] - xs[0]) * i / max(n - 1, 1) + _r.uniform(-18, 18)
        h = _r.uniform(hmin, hmax); w = h * .36
        out.append(f'<path d="M{x:.0f} {ybase - h:.0f} L{x + w:.0f} {ybase} L{x - w:.0f} {ybase}Z"/>')
    return "".join(out)
SCENES["floresta"] = SCENES["floresta"].replace("PINES1", _pines(22, 300, 90, 170, (420, 1200))).replace("PINES2", _pines(18, 305, 60, 120, (380, 1220)))
def _tufo(x, y, h):
    return "".join(f'<path d="M{x:.0f} {y} q{a * .4:.1f} -{h * .6:.0f} {a:.1f} -{h * (1 - abs(a) / 30):.0f}"/>' for a in (-12, -6, -1, 4, 9, 14))
SCENES["campo"] = SCENES["campo"].replace("BIRDS", "".join(f'<path d="M{x} {y} q{w/2:.0f} -{w/3:.0f} {w} 0 q{w/2:.0f} -{w/3:.0f} {w} 0" style="--bd:{-k * 1.3:.1f}s"/>' for k, (x, y, w) in enumerate([(700, 70, 9), (735, 58, 7), (760, 80, 6), (1010, 95, 8), (1040, 84, 6)]))).replace("GRASS", "".join(f'<g style="--gd:{-k * .7:.1f}s">{_tufo(x, 282, h)}</g>' for k, (x, h) in enumerate([(420, 18), (540, 24), (610, 16), (700, 22), (790, 18), (880, 26), (960, 18), (1050, 22), (1130, 18), (1180, 14)])))
def _acacia(x, y, w, h, cor):
    """Acácia-guarda-chuva: tronco que se abre em V e copa plana em camadas."""
    top = y - h  # base da copa
    sw = max(3, w / 26)
    galhos = [f'M{x} {y} C{x + 2} {y - h * .3} {x - 2} {y - h * .45} {x} {y - h * .55}']
    for dx, k in ((-.36, 1), (.4, 1), (-.08, .8), (.16, .85)):
        galhos.append(f'M{x} {y - h * .55} C{x + w * dx * .3} {y - h * .7} {x + w * dx * .8} {y - h * .85} {x + w * dx} {top + 4}')
    tr = "".join(f'<path d="{d}" stroke="{cor}" stroke-width="{sw if i == 0 else sw * .55:.1f}" fill="none" stroke-linecap="round"/>' for i, d in enumerate(galhos))
    def camada(cx, cy, cw, ch):
        n = max(5, int(cw / 22)); pk = []
        for i in range(n + 1):
            px = cx - cw / 2 + cw * i / n
            pk.append((px, cy - ch * (.6 + .4 * (1 - abs(i / n - .5) * 2) ** .5) - (4 if i % 2 else 0)))
        d = f"M{cx - cw / 2:.0f} {cy}"
        for i in range(len(pk) - 1):
            mx, my = (pk[i][0] + pk[i + 1][0]) / 2, (pk[i][1] + pk[i + 1][1]) / 2 + ch * .12
            d += f" Q{pk[i][0]:.0f} {pk[i][1]:.0f} {mx:.0f} {my:.0f}"
        d += f" Q{pk[-1][0]:.0f} {pk[-1][1]:.0f} {cx + cw / 2:.0f} {cy} Q{cx} {cy + ch * .3:.0f} {cx - cw / 2:.0f} {cy}Z"
        return f'<path d="{d}" fill="{cor}"/>'
    copa = camada(x - w * .05, top + 6, w, h * .22) + camada(x + w * .12, top - h * .1, w * .62, h * .16)
    return tr + copa
def _cupim(x, y, h, base, sombra):
    """Cupinzeiro-catedral: torres irregulares de terra, com sulcos verticais."""
    w = h * .62
    pico = [(-.5, 0), (-.42, -.35), (-.34, -.62), (-.22, -.7), (-.14, -1), (-.04, -.92), (.06, -.78), (.16, -.84), (.24, -.6), (.36, -.42), (.46, -.2), (.52, 0)]
    d = "M" + " L".join(f'{x + w * px:.1f} {y + h * py:.1f}' for px, py in pico) + "Z"
    lado = f'M{x + w * .06:.1f} {y - h * .78:.1f} L{x + w * .16:.1f} {y - h * .84:.1f} L{x + w * .24:.1f} {y - h * .6:.1f} L{x + w * .36:.1f} {y - h * .42:.1f} L{x + w * .46:.1f} {y - h * .2:.1f} L{x + w * .52:.1f} {y} L{x + w * .1:.1f} {y}Z'
    sulcos = "".join(f'<path d="M{x + w * a:.1f} {y - 2:.1f} L{x + w * (a * .7):.1f} {y - h * t:.1f}"/>' for a, t in ((-.3, .45), (-.12, .78), (.2, .5)))
    return f'<path d="{d}" fill="{base}"/><path d="{lado}" fill="{sombra}"/><g stroke="{sombra}" stroke-width="1.6" stroke-linecap="round" opacity=".8">{sulcos}</g>'
SCENES["savana"] = (SCENES["savana"]
    .replace("FAR", _acacia(560, 222, 64, 30, "#8c6428") + _acacia(440, 224, 56, 28, "#8c6428"))
    .replace("CEL", _acacia(652, 238, 60, 40, "#3a2a10") + _cupim(632, 258, 34, "#b0622e", "#7d3f1c"))
    .replace("ACACIAS", _acacia(690, 248, 176, 72, "#3a2a10") + _acacia(950, 250, 150, 64, "#2f220c"))
    .replace("MOUNDS", _cupim(818, 260, 78, "#b0622e", "#7d3f1c") + _cupim(842, 260, 46, "#a35a2a", "#73391a") + _cupim(1030, 260, 50, "#a35a2a", "#73391a") + _cupim(470, 258, 56, "#9a5226", "#73391a"))
    .replace("HEAT", "".join(f'<path d="M{x} {y} q15 -6 30 0 t30 0 t30 0" style="--hd:{-k * 1.1:.1f}s"/>' for k, (x, y) in enumerate([(420, 190), (620, 176), (880, 196), (1040, 184)])))
    .replace("GRASS", "".join(f'<g style="--gd:{-k * .7:.1f}s">{_tufo(x, 276, h)}</g>' for k, (x, h) in enumerate([(400, 16), (520, 20), (590, 14), (660, 22), (720, 16), (830, 24), (900, 18), (1060, 22), (1150, 18), (1190, 14), (560, 12), (980, 14)]))))
SCENES["ceu"] = SCENES["ceu"].replace("STARS", "".join(f'<circle cx="{_r.uniform(380, 1200):.0f}" cy="{_r.choice([_r.uniform(4, 26), _r.uniform(140, 172)]):.0f}" r="{_r.choice([.8, 1, 1.2, 1.6])}" style="--tw:{_r.uniform(2.5, 6):.1f}s;--td:{-_r.uniform(0, 6):.1f}s"/>' for _ in range(70)))
SCENES["circuito"] = (SCENES["circuito"]
    .replace("FERNS", "".join(f'<path d="M{x} 300 q-14 -40 -2 -78 q6 36 4 78z"/><path d="M{x + 10} 300 q10 -34 28 -56 q-12 30 -18 56z"/>' for x in (40, 130, 260, 1120, 1170))))
# Trilhas temáticas: cruzam as trilhas oficiais sem tirar nenhum jogo do lugar (decisão 0021)
TEMATICAS = [
    ("mf", "Matemática e Finanças", "Math and Finance",
     "Para quem gosta de números: da matemática e da estatística ao dinheiro do dia a dia e às finanças das empresas.",
     "For people who like numbers: from math and statistics to everyday money and company finance.",
     [["nautilus-math"], ["finch-stat"], ["penguin-money"], ["fox-fin"]], ["squirrel-sheet"], "Ferramenta de apoio", "Support tool"),
]
RESUMO["mf"] = ("Conjuntos, vetores, matrizes e grafos; estatística para medir incerteza; juros, orçamento, crédito e investimento; e, por fim, demonstrações financeiras, fluxo de caixa e valuation.",
                "Sets, vectors, matrices and graphs; statistics to measure uncertainty; interest, budgeting, credit and investing; and finally financial statements, cash flow and valuation.",
                "A decidir com números, da sua vida financeira ao valor de uma empresa, com planilhas como ferramenta de trabalho.",
                "Deciding with numbers, from your own finances to what a company is worth, with spreadsheets as a working tool.")
TNO = {"mf": "∑"}
SCENES["grafico"] = (SCENES["grafico"]
    .replace("SIMBOLOS", "".join(f'<text x="{x}" y="{y}" style="--sd:{-k * 1.4:.1f}s">{c}</text>' for k, (x, y, c) in enumerate([(470, 80, "∑"), (640, 60, "π"), (1080, 170, "R$"), (1150, 260, "√")]))))
THEME = {"01": ("ceu", "Céu noturno", "Night sky"), "02": ("floresta", "Floresta", "Forest"), "03": ("savana", "Savana dourada", "Golden savanna"), "04": ("oceano", "Oceano", "Ocean"), "05": ("circuito", "Clareira de Lúmen", "Lúmen glade"), "06": ("campo", "Campo ao entardecer", "Meadow at dusk"), "mf": ("grafico", "Trilha temática · cruza as oficiais", "Theme track · crosses the official ones")}

POR_SLUG = {g[0]: g for g in LIVE + EMENTA_GRADE}
def grupo_core(t):
    gs = [POR_SLUG[sl[0]] for sl in t[5]]
    nl = sum(1 for g in gs if g[12])
    st = (f"{nl} de {len(gs)} no ar", f"{nl} of {len(gs)} live") if len(gs) > 1 else (("No ar", "Live") if nl else ("Ementa no ar", "Syllabus live"))
    cards = chr(10).join(poster(NUM[g[0]], g, True, wide=(len(gs) % 2 == 1 and g is gs[-1])) for g in gs)
    return f'''        <div class="grupo" id="grupo-{t[0]}">
          <div class="grupo-h"><span class="grupo-n">{t[0]}</span><div>{T(t[1], t[2], "h3")}{T(st[0], st[1], "p")}</div></div>
          <div class="posters-big">
{cards}
          </div>
        </div>'''

def track(t):
    num, tpt, ten, dpt, den, route, extra, xpt, xen = t
    chips = "".join(f'<a class="chip{" live" if G[s][12] else (" por-vir" if s in FUT else "")}" href="#{s}" style="--c:{G[s][3]}"><img src="{icone(s)}" alt="" width="18" height="18">{G[s][1]}</a>' for s in extra)
    stops = "".join(stop(r, k, num) for k, r in enumerate(route))
    nvivo = sum(1 for r in route for sl in r if G[sl][12])
    th, tlp, tle = THEME[num]
    bubbles = "".join(f'<i style="--x:{(k * 29 + 7) % 100}%;--t:{6 + (k * 5) % 7}s;--dl:{-(k * 1.3):.1f}s;--s:{3 + k % 4}px"></i>' for k in range(14)) if th == "oceano" else ""
    motes = "".join(f'<i style="--x:{(k * 31 + 11) % 100}%;--y:{(k * 47) % 80 + 10}%;--t:{7 + (k * 3) % 6}s;--dl:{-(k * 1.7):.1f}s"></i>' for k in range(10)) if th == "floresta" else ""
    flies = "".join(f'<b style="--x:{(k * 23 + 5) % 100}%;--y:{(k * 41) % 70 + 12}%;--t:{5 + (k * 3) % 5}s;--dl:{-(k * 1.1):.1f}s"></b>' for k in range(16)) if th == "circuito" else ""
    return f'''      <li class="track theme-{th}" id="trilha-{num}">
        <div class="scene" aria-hidden="true">{SCENES[th]}<div class="particles">{bubbles}{motes}{flies}</div></div>
        <div class="track-head"><span class="tno">{TNO.get(num, num)}</span><div>{T(tlp, tle, "span", "theme-tag")}{T(tpt, ten, "h3")}{T(dpt, den)}<div class="resumo-trilha"><div>{T("O que você aprende", "What you learn", "b")}{T(RESUMO[num][0], RESUMO[num][1], "span")}</div><div>{T("Aonde você chega", "Where you get", "b")}{T(RESUMO[num][2], RESUMO[num][3], "span")}</div></div><p class="conta-trilha">{T(f"{len(route)} jogo" + ("s" if len(route) > 1 else ""), f"{len(route)} game" + ("s" if len(route) > 1 else ""), "span")}{T(f"{nvivo} no ar", f"{nvivo} live", "span", "vivo") if nvivo else ""}</p></div></div>
        <div class="route-wrap"><svg class="path" aria-hidden="true"><path class="p-base"/><path class="p-flow" pathLength="1"/><circle class="fly" r="4"/></svg><ol class="route" style="--n:{len(route)}">{stops}</ol></div>
        {f'<p class="extra">{T(xpt, xen, "span")}{chips}</p>' if extra else ""}
      </li>'''

MARK = '''<svg class="mark" viewBox="-2 -2 68 68" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17 8c-6 0-8 3-8 8v8c0 4-2 6-5 8 3 2 5 4 5 8v8c0 5 2 8 8 8"/><path d="M47 8c6 0 8 3 8 8v8c0 4 2 6 5 8-3 2-5 4-5 8v8c0 5-2 8-8 8"/></g><path d="M32 34c-5.5 0-10 5.5-10 10 0 3.6 2.6 5.5 5.4 5.5 1.9 0 3-.9 4.6-.9s2.7.9 4.6.9c2.8 0 5.4-1.9 5.4-5.5 0-4.5-4.5-10-10-10z" fill="currentColor"/><ellipse cx="21.5" cy="28" rx="3.4" ry="4.4" transform="rotate(-25 21.5 28)" fill="#ff5a3c"/><ellipse cx="28" cy="20.5" rx="3.4" ry="4.6" transform="rotate(-8 28 20.5)" fill="#b4a9f0"/><ellipse cx="36" cy="20.5" rx="3.4" ry="4.6" transform="rotate(8 36 20.5)" fill="#7fc4c0"/><ellipse cx="42.5" cy="28" rx="3.4" ry="4.4" transform="rotate(25 42.5 28)" fill="#e8c46a"/></svg>'''

ENGINE = [
    ("Código de verdade", "Real code", "Python e JavaScript rodam no próprio navegador, sem instalar nada.", "Python and JavaScript run right in your browser, nothing to install."),
    ("Erro vira explicação", "Mistakes become lessons", "Pistas em três níveis e feedback que mostra o porquê, sem vidas e sem relógio.", "Three levels of hints and feedback that shows why, with no lives and no timer."),
    ("Revisão no momento certo", "Review at the right time", "Revisão espaçada traz de volta o que você já viu, antes de esquecer.", "Spaced review brings back what you've seen before you forget it."),
    ("Seu ritmo, seu progresso", "Your pace, your progress", "Jogue sem conta ou entre para salvar na nuvem, com a mesma conta nos jogos. Funciona offline.", "Play without an account or sign in to save to the cloud, with one account across the games. Works offline."),
    ("Conteúdo testado", "Tested content", "Cada resposta dos exercícios é conferida automaticamente a cada mudança.", "Every exercise answer is checked automatically on every change."),
    ("Aberto de ponta a ponta", "Open end to end", "Código, lições e documentos de concepção ficam públicos para quem quiser ver ou ajudar.", "Code, lessons and design documents are public for anyone to read or help with."),
]
MVV = [
    ("Missão", "Mission", "Ampliar o acesso ao conhecimento tecnológico por meio de experiências interativas e progressivas.", "Widen access to tech knowledge through interactive, step-by-step experiences."),
    ("Visão", "Vision", "Um ecossistema independente, gratuito, bilíngue e aberto de aprendizagem computacional.", "An independent, free, bilingual and open ecosystem for learning computing."),
    ("Valores", "Values", "Curiosidade, rigor, acessibilidade, autonomia, colaboração e transparência.", "Curiosity, rigour, accessibility, autonomy, collaboration and transparency."),
]
DOCS = [
    ("https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/documento-mestre.md", "Documento mestre", "Master document", "Visão, marca, filosofia e roadmap", "Vision, brand, philosophy and roadmap"),
    ("https://github.com/YUCAVALCANTE/code-fauna/tree/main/docs/gdd", "Game Design Documents", "Game Design Documents", "Um por jogo", "One per game"),
    ("https://github.com/YUCAVALCANTE/code-fauna/tree/main/decisoes", "Registro de decisões", "Decision log", "O que mudou e por quê", "What changed and why"),
    ("https://github.com/YUCAVALCANTE/code-fauna/issues", "Sugerir ou relatar", "Suggest or report", "Issues da coleção no GitHub", "Collection issues on GitHub"),
]

# capa: um botão por trilha e um para o Studio (a fileira de ícones não cabe com 40 jogos)
TAG = {"savana": "#f0c27a", "grafico": "#f2c76b", "ceu": "#c9b8ff", "floresta": "#b9d7a6", "oceano": "#9fe0f0", "campo": "#ffcf95", "circuito": "#e8ff7a"}
_ICON = {"01": "octopus-alg", "02": "coral-py", "03": "weaver-hub", "04": "sepia-lab", "05": "axolotl-dl", "06": "raven-sh"}
icons_strip = "".join(f'<a class="atalho" href="#trilha-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><img src="{icone(_ICON[t[0]])}" alt="" width="28" height="28"><span class="atalho-n">{t[0]}</span>{T(t[1], t[2], "span", "atalho-t")}</a>' for t in TRACKS) + \
    "".join(f'<a class="atalho atalho-tematica" href="#trilha-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><span class="atalho-n">{TNO[t[0]]}</span>{T(t[1], t[2], "span", "atalho-t")}</a>' for t in TEMATICAS) + \
    f'<a class="atalho atalho-studio" href="#studio" style="--c:#f0d79a"><img src="img/jogos/morpho-ux.svg" alt="" width="28" height="28"><span class="atalho-n">+12</span>' + T("Studio Experiences", "Studio Experiences", "span", "atalho-t") + '</a>'

import json as _json
_BASE = "https://yucavalcante.com"
def _jogo_ld(g):
    d = {"@type": ["VideoGame", "LearningResource"], "name": g[1], "description": g[13] or g[5],
         "about": g[5], "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
         "learningResourceType": "Jogo educacional", "gamePlatform": "Navegador web"}
    if g[12] or g[0] in EMENTA:
        d["url"] = _BASE + (g[12] or EMENTA[g[0]])
    return d
LD = _json.dumps({
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": _BASE + "/code-fauna/#site", "url": _BASE + "/code-fauna/", "name": "Code Fauna",
         "description": "Jogos gratuitos, bilíngues e open source para aprender tecnologia jogando.", "inLanguage": ["pt-BR", "en"],
         "publisher": {"@id": _BASE + "/code-fauna/#org"}},
        {"@type": "Organization", "@id": _BASE + "/code-fauna/#org", "name": "Code Fauna", "url": _BASE + "/code-fauna/",
         "logo": _BASE + "/code-fauna/img/logo-marca.svg", "slogan": "Different worlds. Different languages. One journey.",
         "founder": {"@type": "Person", "name": "Yury Cavalcante", "url": _BASE + "/"},
         "sameAs": ["https://github.com/YUCAVALCANTE/code-fauna"]},
        {"@type": "ItemList", "name": "Jogos da Code Fauna",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": _jogo_ld(g)} for i, g in enumerate(GAMES + STUDIO)]},
    ]}, ensure_ascii=False, indent=1).replace("</", "<\\/")

page = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="__CSP__">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Code Fauna · Different worlds. Different languages. One journey.</title>
<meta name="description" content="Code Fauna: 40 jogos gratuitos, bilíngues e open source para aprender tecnologia, dos fundamentos à IA, da programação à infraestrutura e à eletrônica.">
<meta name="theme-color" content="#0d1611">
<meta property="og:title" content="Code Fauna">
<meta property="og:description" content="Different worlds. Different languages. One journey. 40 jogos gratuitos e open source para aprender tecnologia.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://yucavalcante.com/code-fauna/">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:image" content="https://yucavalcante.com/code-fauna/img/og-code-fauna.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Code Fauna: a logo e os painéis dos jogos da coleção">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Code Fauna">
<meta name="twitter:description" content="Jogos gratuitos e open source para aprender tecnologia jogando, em português e inglês.">
<meta name="twitter:image" content="https://yucavalcante.com/code-fauna/img/og-code-fauna.png">
<meta name="author" content="Yury Cavalcante">
<link rel="canonical" href="https://yucavalcante.com/code-fauna/">
<link rel="icon" href="img/logo-marca.svg" type="image/svg+xml">
<script type="application/ld+json">
{LD}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..600&family=Inter+Tight:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/code-fauna.css?v=21">
<link rel="stylesheet" href="css/cara-pixel.css?v=7">
<script src="/code-fauna/js/medicao.js" defer></script>
<script src="js/bichos-pixel.js?v=2" defer></script>
<script src="js/cara-pixel.js?v=10" defer></script>
</head>
<body>
<a class="skip" href="#trilhas" data-pt="Pular para as trilhas" data-en="Skip to the tracks">Pular para as trilhas</a>

<header class="hero">
  <canvas class="px cena-capa" aria-hidden="true"></canvas>
  <div class="veu" aria-hidden="true"></div>
  <div class="raios" aria-hidden="true"></div>
  <div class="ev-pilha" aria-hidden="true"></div>
  <nav class="top" aria-label="Code Fauna">
    <a class="back" href="/">← yucavalcante.com</a>
    <div class="links">
      <a href="#manifesto" data-pt="Manifesto" data-en="Manifesto">Manifesto</a>
      <a href="#trilhas" data-pt="Trilhas" data-en="Tracks">Trilhas</a>
      <a href="#core" data-pt="Cursos" data-en="Courses">Cursos</a>
      <a href="#studio" data-pt="Studio" data-en="Studio">Studio</a>
      <a href="#aberto" data-pt="Aberto" data-en="Open">Aberto</a>
    </div>
    <div class="ctl">
      <div class="lang" role="group" aria-label="Idioma / Language">
        <button type="button" data-set-lang="pt" aria-pressed="true">PT</button>
        <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </nav>
  <div class="corner tl">Nº 01 — 40</div>
  <div class="corner tr" data-pt="Edição 2026 · PT / EN" data-en="2026 edition · PT / EN">Edição 2026 · PT / EN</div>
  <div class="hero-in">
    {MARK}
    <h1><span>Code</span> <em>Fauna</em></h1>
    <p class="claim" lang="en">Different worlds. Different languages. One journey.</p>
    {T("40 jogos gratuitos e open source para aprender tecnologia jogando: 28 em seis trilhas e 12 experiências Studio. Cada um é um mundo com mascote, arte e história próprios.", "40 free, open source games to learn tech by playing: 28 across six tracks and 12 Studio experiences. Each one is a world with its own mascot, art and story.", "p", "sub")}
    <div class="hero-actions"><a class="btn primary" href="#trilhas" data-pt="Escolher uma trilha" data-en="Choose a track">Escolher uma trilha</a><a class="btn" href="#jogos" data-pt="Ver os jogos" data-en="See the games">Ver os jogos</a></div>
    <div class="cenario">
      <div class="modo" role="group" aria-label="Lugar / Place" data-aria-pt="Lugar" data-aria-en="Place"><button type="button" data-lugar="floresta" aria-pressed="false" data-pt="Floresta" data-en="Forest">Floresta</button><button type="button" data-lugar="oceano" aria-pressed="false" data-pt="Oceano" data-en="Ocean">Oceano</button></div>
      <div class="modo" role="group" aria-label="Estação do ano / Season" data-aria-pt="Estação do ano" data-aria-en="Season"><button type="button" data-estacao="primavera" aria-pressed="false" data-pt="Primavera" data-en="Spring">Primavera</button><button type="button" data-estacao="verao" aria-pressed="false" data-pt="Verão" data-en="Summer">Verão</button><button type="button" data-estacao="outono" aria-pressed="false" data-pt="Outono" data-en="Autumn">Outono</button><button type="button" data-estacao="inverno" aria-pressed="false" data-pt="Inverno" data-en="Winter">Inverno</button></div>
      <p class="agora-sp"><span id="agora-sp" data-pt="No ritmo de São Paulo" data-en="In step with São Paulo">No ritmo de São Paulo</span></p>
    </div>
  </div>
  <nav class="strip" aria-label="Trilhas da coleção">{icons_strip}</nav>
</header>

<main>
  <section id="manifesto" class="manifesto" aria-labelledby="t-manifesto">
    <div class="wrap">
      {T("Manifesto", "Manifesto", "p", "eyebrow")}
      <h2 id="t-manifesto" class="display" data-pt="Tecnologia não é bicho de sete cabeças." data-en="Tech doesn't have to be scary.">Tecnologia não é bicho de sete cabeças.</h2>
      <div class="cols">
        <div class="lede">
          {T("Muita gente desiste antes de começar. Basta ouvir “Python”, “SQL” ou “terminal” para a tecnologia parecer um bicho de sete cabeças. No primeiro contato, a pessoa precisa entender sintaxe, ferramentas e conceitos abstratos ao mesmo tempo, e a sensação é de que aquilo não é para ela.", "Many people give up before they start. Just hearing “Python”, “SQL” or “terminal” makes tech feel scary. On first contact you have to grasp syntax, tools and abstract ideas all at once, and it feels like it isn't for you.", "p", "big")}
          {T("A Code Fauna nasceu para mudar isso. Não é mais um curso: é uma coleção de jogos feita para ajudar pessoas de verdade a aprender. Cada conceito chega em pequenas etapas, dentro de um mundo com personagens, e cada desafio mostra na hora o efeito do que você fez.", "Code Fauna was born to change that. It isn't just another course: it's a collection of games built to help real people learn. Each concept arrives in small steps, inside a world with characters, and every challenge shows the effect of what you did right away.")}
          {T("É para quem está começando do zero, para estudantes, para quem está mudando de carreira e para quem quer revisar o básico. Os jogos complementam cursos, livros e projetos reais.", "It's for complete beginners, students, career changers and anyone who wants to revisit the basics. The games complement courses, books and real projects.")}
        </div>
        <ol class="mvv">
{chr(10).join(f'          <li><span class="n">0{k+1}</span>{T(a, b, "b")}{T(c, d, "span")}</li>' for k, (a, b, c, d) in enumerate(MVV))}
        </ol>
      </div>
      {T("O que tem por trás", "Under the hood", "h3", "sub-h")}
      {T("Cada jogo tem um motor próprio e um back-end pensado para que aprender seja leve, e não para prender você na tela.", "Every game has its own engine and a back end designed to make learning feel light, not to keep you glued to the screen.", "p", "note")}
      <ul class="engine">
{chr(10).join(f'        <li>{T(a, b, "b")}{T(c, d, "span")}</li>' for a, b, c, d in ENGINE)}
      </ul>
    </div>
  </section>



  <canvas class="px borda-px" data-de="#efe8d8" data-para="#15231a" data-tipo="grama" aria-hidden="true"></canvas>
  <section id="trilhas" class="tracks-sec" aria-labelledby="t-trilhas">
    <div class="fireflies" aria-hidden="true">{"".join(f'<i style="--x:{(k * 37) % 100}%;--y:{(k * 53) % 100}%;--t:{9 + (k * 7) % 8}s;--dl:{-(k * 1.9):.1f}s"></i>' for k in range(16))}</div>
    <div class="wrap">
      {T("Trilhas", "Tracks", "p", "eyebrow")}
      <h2 id="t-trilhas" class="display" data-pt="Escolha seu caminho." data-en="Choose your path.">Escolha seu caminho.</h2>
      {T("Os 28 jogos principais estão em seis trilhas. A ordem é uma sugestão: cada jogo é uma porta de entrada independente e você pode começar por onde quiser.", "The 28 core games sit in six tracks. The order is a suggestion: each game is an independent way in, and you can start wherever you like.", "p", "note")}
      <p class="legend"><span><i class="on"></i>{T("no ar", "live", "span")}</span><span><i class="ementa"></i>{T("ementa no ar, jogável em breve", "syllabus live, playable soon", "span")}</span><span><i class="por-vir"></i>{T("futuro: por enquanto só o GDD", "future: only the GDD for now", "span")}</span></p>
      <ol class="tracks">
{chr(10).join(track(t) for t in TRACKS)}
      </ol>
      {T("Trilhas temáticas", "Theme tracks", "h3", "sub-h tematicas-h")}
      {T("Caminhos que cruzam as trilhas oficiais, sem tirar nenhum jogo do lugar. Cada jogo continua com o número e a trilha dele.", "Paths that cross the official tracks without moving any game. Each game keeps its own number and track.", "p", "note")}
      <ol class="tracks tematicas">
{chr(10).join(track(t) for t in TEMATICAS)}
      </ol>
      <p class="extra tracks-studio">{T("Studio Experiences, fora das trilhas e sem pré-requisitos:", "Studio Experiences, outside the tracks and with no prerequisites:", "span")}{"".join(f'<a class="chip{" live" if G[sl][12] else " por-vir"}" href="#{"studio" if G[sl][12] else sl}" style="--c:{G[sl][3]}"><img src="{icone(sl)}" alt="" width="18" height="18">{G[sl][1]}</a>' for sl in STUDIO_ALL if sl in G)}</p>
    </div>
  </section>

  <canvas class="px borda-px" data-de="#15231a" data-para="#0d1611" data-tipo="po" aria-hidden="true"></canvas>
  <section id="jogos" class="games" aria-labelledby="t-jogos">
    <div class="wrap">
      {T("A coleção", "The collection", "p", "eyebrow")}
      <h2 id="t-jogos" class="display" data-pt="40 jogos, dois jeitos de aprender." data-en="40 games, two ways to learn.">40 jogos, dois jeitos de aprender.</h2>
      {T(f"São 28 cursos profissionais de tecnologia, organizados nas seis trilhas, e 12 experiências Studio, mais curtas e sem pré-requisitos. Escolha um grupo para ver os jogos dele. Já estão no ar {len(LIVE)} cursos e {len(LIVE_STUDIO)} experiências; os demais já têm a ementa publicada ou o GDD.", f"There are 28 professional tech courses, organised in the six tracks, and 12 Studio experiences, shorter and with no prerequisites. Pick a group to see its games. {len(LIVE)} courses and {len(LIVE_STUDIO)} experiences are already live; the rest have their syllabus or GDD online.", "p", "note")}
      <div class="abas" role="tablist" aria-label="Grupos de jogos" data-aria-pt="Grupos de jogos" data-aria-en="Game groups">
        <button type="button" class="aba" role="tab" id="aba-core" aria-controls="core" aria-selected="true"><span class="aba-n">28</span><span class="aba-txt"><b data-pt="Cursos profissionais" data-en="Professional courses">Cursos profissionais</b><small data-pt="Programação, dados, infraestrutura e eletrônica, nas seis trilhas" data-en="Programming, data, infrastructure and electronics, in the six tracks">Programação, dados, infraestrutura e eletrônica, nas seis trilhas</small></span></button>
        <button type="button" class="aba" role="tab" id="aba-studio" aria-controls="studio" aria-selected="false" tabindex="-1"><span class="aba-n">12</span><span class="aba-txt"><b data-pt="Experiências Studio" data-en="Studio experiences">Experiências Studio</b><small data-pt="Design, produto, finanças, planilhas e IA no dia a dia, sem pré-requisitos" data-en="Design, product, finance, spreadsheets and everyday AI, no prerequisites">Design, produto, finanças, planilhas e IA no dia a dia, sem pré-requisitos</small></span></button>
      </div>
      <div class="painel" role="tabpanel" id="core" aria-labelledby="aba-core">
        <span id="o-que-vem" class="ancora" aria-hidden="true"></span>
        <nav class="ir-trilha" aria-label="Ir para a trilha" data-aria-pt="Ir para a trilha" data-aria-en="Go to track">{"".join(f'<a href="#grupo-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><b>{t[0]}</b>{T(t[1], t[2], "span")}</a>' for t in TRACKS)}</nav>
{chr(10).join(grupo_core(t) for t in TRACKS)}
      </div>
      <div class="painel" role="tabpanel" id="studio" aria-labelledby="aba-studio">
        <div class="grupo-h">
          <span class="grupo-n">+12</span>
          <div>{T("Studio Experiences", "Studio Experiences", "h3")}{T(f"Fora das trilhas e sem pré-requisitos, para jogar antes, durante ou depois dos cursos. {len(LIVE_STUDIO)} de 12 no ar.", f"Outside the tracks and with no prerequisites, to play before, during or after the courses. {len(LIVE_STUDIO)} of 12 live.", "p")}</div>
        </div>
        <div class="posters-big">
{chr(10).join(poster(0, g, True, wide=(len(STUDIO_GRADE) % 2 == 1 and g is STUDIO_GRADE[-1]), no=f"Nº {NUM[g[0]]:02d} · Studio") for g in STUDIO_GRADE)}
        </div>
      </div>
    </div>
  </section>

  <div class="faixa-px" aria-hidden="true"><canvas class="px"></canvas></div>
  <section id="aberto" class="open" aria-labelledby="t-aberto">
    <div class="wrap">
      {T("Aberto", "Open", "p", "eyebrow")}
      <h2 id="t-aberto" class="display" data-pt="Feito às claras." data-en="Built in the open.">Feito às claras.</h2>
      {T("Os documentos de concepção, os GDDs e o registro de decisões são públicos. Correções, traduções, sugestões de exercícios e relatos de problemas são bem-vindos.", "The design documents, GDDs and decision log are public. Fixes, translations, exercise ideas and bug reports are welcome.", "p", "note")}
      <div class="docs">
{chr(10).join(f'        <a href="{u}">{T(a, b, "b")}{T(c, d, "span")}<span class="arrow" aria-hidden="true">↗</span></a>' for u, a, b, c, d in DOCS)}
      </div>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap">
    <p class="foot-claim" lang="en">Different worlds.<br>Different languages.<br><em>One journey.</em></p>
    <ul class="promises">
      <li>{T("Grátis, sem anúncios", "Free, no ads", "b")}{T("Todos os jogos são gratuitos e nenhum exibe propaganda.", "Every game is free and none shows ads.", "span")}</li>
      <li>{T("Errar faz parte", "Mistakes are part of it", "b")}{T("Não existem vidas para perder: o erro vira explicação e você tenta de novo.", "There are no lives to lose: a mistake becomes an explanation and you try again.", "span")}</li>
      <li>{T("No seu ritmo", "At your own pace", "b")}{T("Sem relógio e sem pressa. Você para e volta quando quiser.", "No timer, no rush. Stop and come back whenever you like.", "span")}</li>
    </ul>
    <p class="foot-note foot-links"><a href="validar/">{T("Validar um certificado", "Validate a certificate", "span")}</a><a href="privacidade/">{T("Privacidade", "Privacy", "span")}</a><a href="termos/">{T("Termos de uso", "Terms of use", "span")}</a></p>
    {T("Code Fauna é um projeto independente de Yury Cavalcante.", "Code Fauna is an independent project by Yury Cavalcante.", "p", "foot-note")}
    <p class="foot-note">{T("Tempo em São Paulo:", "Weather in São Paulo:", "span")} <a href="https://open-meteo.com/">Open-Meteo</a> (CC BY 4.0)</p>
  </div>
  <div class="grama-fim" aria-hidden="true"><canvas class="px"></canvas></div>
</footer>

<script>
  (function () {{
    var KEY = 'code-fauna-idioma';
    function set(lang) {{
      document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
      document.querySelectorAll('[data-pt]').forEach(function (el) {{ el.textContent = el.getAttribute('data-' + lang); }});
      document.querySelectorAll('[data-set-lang]').forEach(function (b) {{ b.setAttribute('aria-pressed', String(b.dataset.setLang === lang)); }});
      document.querySelectorAll('[data-aria-pt]').forEach(function (el) {{ el.setAttribute('aria-label', el.getAttribute('data-aria-' + lang)); }});
      try {{ localStorage.setItem(KEY, lang); }} catch (e) {{}}
    }}
    document.querySelectorAll('[data-set-lang]').forEach(function (b) {{ b.addEventListener('click', function () {{ set(b.dataset.setLang); }}); }});
    var saved = null; try {{ saved = localStorage.getItem(KEY); }} catch (e) {{}}
    var lang = saved || ((navigator.language || 'pt').toLowerCase().indexOf('pt') === 0 ? 'pt' : 'en');
    if (lang !== 'pt') set(lang);
    var abas = Array.prototype.slice.call(document.querySelectorAll('.aba'));
    var paineis = abas.map(function (a) {{ return document.getElementById(a.getAttribute('aria-controls')); }});
    function mostrar(i, foco) {{
      abas.forEach(function (a, k) {{
        var on = k === i;
        a.setAttribute('aria-selected', String(on)); a.tabIndex = on ? 0 : -1;
        paineis[k].hidden = !on;
      }});
      if (foco) abas[i].focus();
    }}
    function painelDe(id) {{
      if (!id) return -1;
      var el = document.getElementById(id); if (!el) return -1;
      for (var k = 0; k < paineis.length; k++) if (paineis[k] === el || paineis[k].contains(el)) return k;
      return -1;
    }}
    function peloEndereco(rolar) {{
      var id = decodeURIComponent(location.hash.slice(1)), k = painelDe(id);
      if (k < 0) return;
      mostrar(k, false);
      if (rolar) {{
        var alvo = (id === 'core' || id === 'studio') ? document.querySelector('.abas') : document.getElementById(id);
        if (alvo) alvo.scrollIntoView({{ block: 'start' }});
      }}
    }}
    if (abas.length) {{
      mostrar(0, false);
      abas.forEach(function (a, i) {{
        a.addEventListener('click', function () {{ mostrar(i, false); if (history.replaceState) history.replaceState(null, '', '#' + paineis[i].id); }});
        a.addEventListener('keydown', function (e) {{
          var n = abas.length, j = null;
          if (e.key === 'ArrowRight' || e.key === 'ArrowDown') j = (i + 1) % n;
          else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') j = (i - 1 + n) % n;
          else if (e.key === 'Home') j = 0; else if (e.key === 'End') j = n - 1;
          if (j !== null) {{ e.preventDefault(); mostrar(j, true); if (history.replaceState) history.replaceState(null, '', '#' + paineis[j].id); }}
        }});
      }});
      peloEndereco(true);
      window.addEventListener('hashchange', function () {{ peloEndereco(true); }});
    }}
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function centers(route) {{
      var r = route.getBoundingClientRect();
      return Array.prototype.map.call(route.children, function (li) {{
        var rings = li.querySelectorAll('.ring'), x = 0, y = 0;
        rings.forEach(function (g) {{ var b = g.getBoundingClientRect(); x += b.left + b.width / 2 - r.left; y += b.top + b.height / 2 - r.top; }});
        return [x / rings.length, y / rings.length];
      }});
    }}
    function draw() {{
      document.querySelectorAll('.route-wrap').forEach(function (w) {{
        var route = w.querySelector('.route'), svg = w.querySelector('svg.path');
        var pts = centers(route); if (pts.length < 2) return;
        var W = route.offsetWidth, H = route.offsetHeight;
        svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('width', W); svg.setAttribute('height', H);
        var vertical = Math.abs(pts[pts.length - 1][0] - pts[0][0]) < Math.abs(pts[pts.length - 1][1] - pts[0][1]);
        var d = 'M' + pts[0][0] + ' ' + pts[0][1];
        for (var i = 1; i < pts.length; i++) {{
          var a = pts[i - 1], b = pts[i], sway = (i % 2 ? 1 : -1) * 26;
          if (vertical) {{ var dy = (b[1] - a[1]) / 2; d += ' C' + (a[0] + sway) + ' ' + (a[1] + dy) + ' ' + (b[0] + sway) + ' ' + (b[1] - dy) + ' ' + b[0] + ' ' + b[1]; }}
          else {{ var dx = (b[0] - a[0]) / 2; d += ' C' + (a[0] + dx) + ' ' + (a[1] + sway) + ' ' + (b[0] - dx) + ' ' + (b[1] + sway) + ' ' + b[0] + ' ' + b[1]; }}
        }}
        svg.querySelector('.p-base').setAttribute('d', d);
        svg.querySelector('.p-flow').setAttribute('d', d);
        svg.style.setProperty('--path', 'path("' + d + '")');
      }});
    }}
    draw(); window.addEventListener('resize', draw);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
    var tracks = document.querySelectorAll('.track');
    if ('IntersectionObserver' in window) {{
      var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}); }}, {{ threshold: .2 }});
      tracks.forEach(function (t) {{ io.observe(t); }});
    }} else {{ tracks.forEach(function (t) {{ t.classList.add('in'); }}); }}
  }})();
</script>
</body>
</html>
'''
# CSP (segurança): só roda script daqui; o script em linha entra pelo hash, calculado agora
# para nunca ficar velho quando o texto dele mudar. Guia: docs/seguranca.md.
import base64 as _b64, hashlib as _hl, re as _re
_hashes = " ".join("'sha256-" + _b64.b64encode(_hl.sha256(m.encode()).digest()).decode() + "'"
                   for m in _re.findall(r"<script>(.*?)</script>", page, _re.S))
CSP = ("default-src 'self'; script-src 'self' " + _hashes + "; "
       "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
       "img-src 'self' data: https://*.goatcounter.com; connect-src 'self' https://*.goatcounter.com https://api.open-meteo.com; "
       "object-src 'none'; base-uri 'self'; form-action 'none'")
page = page.replace("__CSP__", CSP, 1)
open(OUT, "w").write(page)
