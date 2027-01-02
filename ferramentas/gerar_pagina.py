#!/usr/bin/env python3
"""Gera a página /code-fauna/ (index.html) do hub Code Fauna.
Uso:
  python3 ferramentas/gerar_pagina.py              # grava o index.html
  python3 ferramentas/gerar_pagina.py saida.html   # grava em outro arquivo
  python3 ferramentas/gerar_pagina.py --conferir   # só confere se o index.html está em dia, sem gravar"""
import html, os, sys

CONFERIR = "--conferir" in sys.argv
_saida = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = _saida[0] if _saida else "index.html"

def T(pt, en, tag="p", cls="", attrs=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{html.escape(pt)}" data-en="{html.escape(en)}">{html.escape(pt)}</{tag}>'

# jogo: slug, nome, cor de fundo, cor de destaque, cor do texto, área pt/en, slogan, mascote pt/en, arte pt/en, link
GAMES = [
    ("coral-py", "Coral.py", "#140c28", "#ff5a3c", "#f6efe4", "Python e análise de dados", "Python and data analysis",
     "Learn Python one step at a time.", "cobra-coral", "coral snake", "Pixel Art 8-bit", "8-bit pixel art", "/coral-py/",
     "Do primeiro print a pandas, gráficos e uma árvore de decisão, com Python de verdade no navegador e dados reais. Depois do curso, a trilha do rio traz 15 missões avançadas de Python de trabalho: testes, classes, API e pandas.",
     "From your first print to pandas, charts and a decision tree, with real Python in the browser and real data. After the course, the river trail brings 15 advanced missions of Python at work: tests, classes, APIs and pandas."),
    ("silk-web", "Silk.web", "#2a2046", "#c9b8f2", "#f3eefb", "HTML, CSS e JavaScript", "HTML, CSS and JavaScript",
     "Learn to weave the web.", "aranha", "spider", "Isométrico vetorial 2.5D", "2.5D isometric vector", "/silk-web/",
     "A cidade de Loom perdeu seus fios. Cada linha de código tece um de volta, e os prédios se erguem conforme você aprende.",
     "The city of Loom lost its threads. Every line of code weaves one back, and buildings rise as you learn."),
    ("sepia-lab", "Sepia.lab", "#13233a", "#e9c98f", "#f3ead6", "Lógica, dados e IA", "Logic, data and AI",
     "Think. Discover. Learn.", "sépia", "cuttlefish", "Retrofuturismo científico", "Retro-futuristic science", "/sepia-lab/",
     "No Observatório Nereida, você investiga com a sépia Sepia: formula hipóteses, testa regras, lê dados e questiona uma IA que erra. Na Fossa, o nível avançado, são mais 15 missões em Python, de um teste estatístico a uma pequena rede neural.",
     "At the Nereida Observatory, you investigate alongside Sepia the cuttlefish: form hypotheses, test rules, read data and question an AI that makes mistakes. In the Trench, the advanced level, there are 15 more missions in Python, from a statistical test to a small neural network."),
    ("mole-sql", "Mole.sql", "#2b1d10", "#e0a95a", "#f3e6cf", "Bancos de dados e SQL", "Databases and SQL",
     "Dig deeper. Find answers.", "toupeira", "mole", "Ilustração lateral 2D", "2D side view", "/mole-sql/",
     "Numa comunidade subterrânea de câmaras conectadas, você e a toupeira Mole recuperam registros perdidos com SQL de verdade, rodando no navegador. Na Mina Funda, o nível avançado, são mais 15 missões: funções de janela, recursão, concorrência, migração, segurança e consultas lentas.",
     "In an underground community of connected chambers, you and Mole the mole recover lost records with real SQL, running in the browser. In the Deep Mine, the advanced level, there are 15 more missions: window functions, recursion, concurrency, migration, security and slow queries."),
    ("beaver-flow", "Beaver.flow", "#173a4f", "#7cc0e6", "#eef6fb", "Engenharia de dados", "Data engineering",
     "Build the flow.", "castor", "beaver", "Diorama 3D", "3D diorama", "/beaver-flow/",
     "Ao lado do castor Beaver, você conecta fontes, trata dados em camadas e rastreia falhas até o pipeline entregar números confiáveis. Terminar sem erro não basta: tem que estar certo. No nível avançado, são mais 14 missões de SQL, Airflow e modelos de dados.",
     "Alongside Beaver the beaver, you connect sources, clean data in layers and trace failures until the pipeline delivers numbers you can trust. Finishing without errors is not enough: it has to be right. The advanced level adds 14 missions of SQL, Airflow and data models."),
    ("hermit-rs", "Hermit.rs", "#212833", "#ecc482", "#f5efe6", "Rust e engenharia de software", "Rust and software engineering",
     "Build. Borrow. Master.", "caranguejo-eremita", "hermit crab", "Low-poly 3D industrial", "Industrial low-poly 3D", "/hermit-rs/",
     "Na estação Nacre, você aprende Rust do zero com o caranguejo Hermit: lê programas de verdade, prevê o que o compilador diz e conserta as máquinas.",
     "On Nacre station, you learn Rust from zero with Hermit the crab: read real programs, predict what the compiler says and repair the machines."),
    ("raven-sh", "Raven.sh", "#0c120a", "#a6e07a", "#e3f2d6", "Linux, Git e DevOps", "Linux, Git and DevOps",
     "Command your world.", "corvo", "raven", "Retrocomputação CRT", "CRT retro computing", "/raven-sh/",
     "Com o corvo Raven, você reativa sistemas pelo terminal: inspeciona antes de mudar, versiona com Git, resolve conflitos e publica em simulação, sem tocar no seu computador. No turno da noite, o nível avançado, você atende 14 chamados com serviço caído, Git remoto, contêiner e Kubernetes.",
     "With Raven the raven, you bring systems back through the terminal: inspect before changing, version with Git, resolve conflicts and ship in a simulation, without touching your own computer. On the night shift, the advanced level, you handle 14 tickets with failed services, remote Git, containers and Kubernetes."),
    ("tern-net", "Tern.net", "#1f5fa8", "#f2c230", "#ffffff", "Redes de computadores", "Computer networks",
     "Everything is connected.", "andorinha-do-mar", "tern", "Minimalismo geométrico", "Geometric minimalism", "/tern-net/",
     "Com a andorinha-do-mar Tern, você acompanha cada mensagem de ilha em ilha: descobre endereços, nomes e rotas, observa o tráfego e encontra, pelas evidências, onde a rede falhou. Na Grande Travessia, o nível avançado, são mais 16 estações: VLAN, OSPF, BGP, IPv6, firewall, DNSSEC, TLS e leitura de pacotes.",
     "With Tern the tern, you follow every message from island to island: discover addresses, names and routes, watch the traffic and find, from the evidence, where the network failed. The Great Crossing, the advanced level, adds 16 stations: VLANs, OSPF, BGP, IPv6, firewalls, DNSSEC, TLS and packet reading."),
    ("mantis-sec", "Mantis.sec", "#15131c", "#6fe0a0", "#ece8f5", "Segurança cibernética defensiva", "Defensive cybersecurity",
     "Protect what matters.", "louva-a-deus", "mantis", "Cyberpunk neon noir", "Neon noir cyberpunk", "/mantis-sec/",
     "Com o louva-a-deus Mantis, você investiga alertas em casos simulados: separa suspeita de evidência, protege acessos e dados e recupera o serviço depois de um incidente.",
     "With Mantis the mantis, you investigate alerts in simulated cases: tell suspicion from evidence, protect access and data, and restore the service after an incident."),
    ("nautilus-math", "Nautilus.math", "#141a3a", "#e8c46a", "#f3ead2", "Matemática computacional", "Computational mathematics",
     "Discover the patterns of nature.", "náutilo", "nautilus", "Arte generativa", "Generative art", "/nautilus-math/",
     "Com o náutilo Nautilus, você prevê, calcula e justifica: conjuntos, vetores, grafos e otimização, a matemática por trás dos dados e da IA, sem decorar fórmulas. No nível avançado, são mais 14 missões para resolver no papel, de provas por indução a integral e criptografia.",
     "With Nautilus the nautilus, you predict, calculate and justify: sets, vectors, graphs and optimization, the math behind data and AI, without memorizing formulas. The advanced level adds 14 missions to work out on paper, from proofs by induction to integrals and cryptography."),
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
     "Do recife à fossa, no arquivo submerso do polvo Octo: passos, custo, vetores, busca, pilhas, hash, ordenação, recursão, árvores, grafos e estratégias, em 12 mundos. Do zero, sem programar. Depois, em Octópolis, o nível avançado, você escreve o código em 15 missões e vê cada passo rodar.",
     "From reef to trench, in Octo the octopus's sunken archive: steps, cost, arrays, search, stacks, hashing, sorting, recursion, trees, graphs and strategies, in 12 worlds. From zero, no coding. Then, in Octopolis, the advanced level, you write the code in 15 missions and watch every step run."),
    # nº 18 no portfólio oficial; jogável com os 12 mundos desde 23/12/2026
    ("elephant-gov", "Elephant.gov", "#16352a", "#d6a443", "#f1ecdc", "Governança de dados e IA", "Data and AI governance",
     "Build trust in information.", "elefante", "elephant", "Encadernação em couro e ouro", "Gold-tooled leather binding", "/elephant-gov/",
     "No Arquivo Atlas, a elefanta Elephant ajuda você a deixar os números confiáveis: dono e guardião, catálogo e glossário, regras de qualidade, dados mestres, linhagem, LGPD, controle de acesso e a governança dos modelos de IA. São 12 mundos, 36 casos e um projeto final, do zero. O nível avançado, na Casa-Forte, tem mais 14 missões: incidente, relatório de impacto, viés e um dossiê sorteado para cada pessoa.",
     "In the Atlas Archive, Elephant helps you make numbers trustworthy: owners and stewards, catalogue and glossary, quality rules, master data, lineage, privacy law, access control and AI model governance. 12 worlds, 36 cases and a final project, from zero. The advanced level, in the Strongroom, adds 14 missions: incident response, impact report, bias and a dossier drawn for each person."),
    # nº 22 no portfólio oficial; jogável com os 12 mundos desde 23/12/2026
    ("falcon-cloud", "Falcon.cloud", "#1d3557", "#f2b44a", "#edf3fa", "Cloud e sistemas distribuídos", "Cloud and distributed systems",
     "Think beyond one machine.", "falcão-peregrino", "peregrine falcon", "Origami de papel dobrado", "Folded-paper origami", "/falcon-cloud/",
     "Com o falcão Falcon, você mantém o Arquipélago Cirrus de pé quando uma ilha inteira cai: modelos de serviço, zonas e regiões, escala, partição e consistência, SLO, backup, incidentes, custo e segurança, em 12 mundos com simulações e um projeto final.",
     "With Falcon the falcon, you keep the Cirrus Archipelago running when a whole island falls: service models, zones and regions, scaling, partitions and consistency, SLOs, backups, incidents, cost and security, in 12 worlds with simulations and a final project."),
    # nº 36 no portfólio oficial; jogável com os 10 mundos desde 23/12/2026
    ("turtle-geo", "Turtle.geo", "#201c17", "#e4704f", "#f4ecde", "Geoespacial com Python", "Geospatial with Python",
     "Read the map. Code the world.", "tartaruga marinha", "sea turtle", "Xilogravura de cordel", "Cordel woodcut", "/turtle-geo/",
     "Com a tartaruga Turtle, você viaja pelo Brasil e imprime um atlas, página por página: coordenadas, distâncias, projeções, camadas, junções espaciais, mapas temáticos, rotas de rio e imagens de satélite. O Python roda de verdade no navegador, em 10 mundos e um projeto final. No Mar Alto, o nível avançado, são mais 13 missões de código: projeções, dados sujos, índice espacial, interpolação e Moran.",
     "With Turtle the sea turtle, you travel through Brazil and print an atlas, page by page: coordinates, distances, projections, layers, spatial joins, thematic maps, river routes and satellite images. Real Python runs in the browser, in 10 worlds and a final project. On the High Seas, the advanced level, there are 13 more code missions: projections, messy data, spatial index, interpolation and Moran."),
    # nº 15 no portfólio oficial; jogável com os 18 mundos desde 23/12/2026
    ("raccoon-ml", "Raccoon.ml", "#1b2150", "#eaa43a", "#efe6d1", "Machine learning clássico", "Classical machine learning",
     "Learn patterns. Test predictions.", "mão-pelada", "crab-eating raccoon", "Colagem de laboratório", "Lab collage", "/raccoon-ml/",
     "No laboratório da estação Mosaic, o mão-pelada Raccoon ajuda você a separar padrões úteis dos que surgem por acaso: baseline, divisão sem vazamento, regressão, árvores, SVM, Naive Bayes, k-means, PCA, métricas, validação cruzada e pipelines. O Python com scikit-learn roda de verdade no navegador, em 18 mundos e um projeto final. Na Passarela do Mangue, o nível avançado, são mais 13 missões de código: XGBoost, LightGBM, DBSCAN, Isolation Forest e calibração.",
     "In the Mosaic Station lab, Raccoon the crab-eating raccoon helps you tell useful patterns from chance ones: baselines, leak-free splits, regression, trees, SVMs, Naive Bayes, k-means, PCA, metrics, cross-validation and pipelines. Real Python with scikit-learn runs in the browser, in 18 worlds and a final project. On the Mangrove Boardwalk, the advanced level, there are 13 more coding missions: XGBoost, LightGBM, DBSCAN, Isolation Forest and calibration."),
    # nº 16 no portfólio oficial; jogável com os 18 mundos desde 23/12/2026
    ("axolotl-dl", "Axolotl.dl", "#231a45", "#5fe0e6", "#efeafd", "Deep learning", "Deep learning",
     "Build networks. Understand learning.", "axolote", "axolotl", "Vidro de maçarico sob luz negra", "Lampworked glass under black light", "/axolotl-dl/",
     "No laboratório Synapse, uma rede neural de vidro parou de aprender. Com o axolote Axolotl, você conserta a rede peça por peça: tensores, neurônios, gradientes, backpropagation, convoluções, atenção e transformers, treinando redes de verdade no navegador, em 18 mundos e um projeto final. No nível avançado, são 21 oficinas de código em Python, do autograd a um mini-GPT, com AlexNet, VGG, ResNet, autoencoders, transfer learning e casos de câncer de mama, churn e detecção de intrusão.",
     "In the Synapse lab, a glass neural network stopped learning. With Axolotl the axolotl, you fix it piece by piece: tensors, neurons, gradients, backpropagation, convolutions, attention and transformers, training real networks in the browser, in 18 worlds and a final project. The advanced level has 21 Python code workshops, from autograd to a mini-GPT, with AlexNet, VGG, ResNet, autoencoders, transfer learning and breast cancer, churn and intrusion detection cases."),
    # nº 37 no portfólio oficial (decisão 0031); jogável com os 10 mundos desde 23/12/2026
    ("meerkat-bot", "Meerkat.bot", "#2a1f3a", "#ff9a52", "#fbf0e4", "Aplicações com IA, RAG e agentes", "AI applications, RAG and agents",
     "Build it. Watch it.", "suricato", "meerkat", "Serigrafia em camadas", "Layered screen printing", "/meerkat-bot/",
     "Com o suricato Meerkat, você constrói aplicações com IA que dá para vigiar: chamadas e custo, saída estruturada, contexto, RAG com fonte, busca híbrida, ferramentas, agentes, avaliação e segurança. O Python roda de verdade no navegador, com modelos simulados e sem chave de API, em 10 mundos e um projeto final.",
     "With Meerkat the meerkat, you build AI applications you can keep an eye on: calls and cost, structured output, context, RAG with sources, hybrid search, tools, agents, evaluation and security. Real Python runs in the browser, with simulated models and no API key, in 10 worlds and a final project."),
    # nº 35 no portfólio oficial (decisão 0031); jogável com os 10 mundos desde 24/12/2026
    ("armadillo-ts", "Armadillo.ts", "#1b2440", "#e8b04a", "#f3f0fa", "TypeScript e React", "TypeScript and React",
     "Shape it. Trust it.", "tatu-bola", "three-banded armadillo", "Vitral artesanal", "Handcrafted stained glass", "/armadillo-ts/",
     "Uma catedral perdeu seus vitrais. Com o tatu-bola Armadillo, você refaz cada peça com contratos que combinam: inferência, uniões, genéricos, componentes, hooks, formulários acessíveis, dados de fora, testes e arquitetura. O compilador do TypeScript e o React rodam de verdade no navegador, em 10 mundos e um projeto final.",
     "A cathedral lost its stained glass. With Armadillo the three-banded armadillo, you rebuild each pane with contracts that match: inference, unions, generics, components, hooks, accessible forms, outside data, tests and architecture. The real TypeScript compiler and React run in the browser, in 10 worlds and a final project."),
    # nº 23 no portfólio oficial; jogável com os 18 mundos desde 23/12/2026
    ("firefly-ino", "Firefly.ino", "#102a1c", "#e8f060", "#eef7e6", "Eletrônica e Arduino", "Electronics and Arduino",
     "Code the physical world.", "vaga-lume", "firefly", "Diorama de papel recortado", "Paper-cut diorama", "/firefly-ino/",
     "Na mata atlântica à noite, a vaga-lume Firefly ajuda você a reacender a floresta: tensão e corrente, a lei de Ohm, o primeiro LED, sinais, PWM, sensores, motores, telas, I2C, ESP32, MQTT e baixo consumo, com circuitos simulados. São 18 mundos e 36 lições, do zero. No Avesso da Placa, o nível avançado, são mais 15 missões de circuito e código Arduino.",
     "In the Atlantic Forest at night, Firefly helps you relight the woods: voltage and current, Ohm's law, the first LED, signals, PWM, sensors, motors, displays, I2C, ESP32, MQTT and low power, with simulated circuits. 18 worlds and 36 lessons, from zero. On the Underside of the Board, the advanced level, there are 15 more missions of circuits and Arduino code."),
    # nº 17 no portfólio oficial; jogável com os 12 conveses desde 25/12/2026
    ("orca-ml", "Orca.ml", "#06182a", "#a9d8f0", "#dff3ff", "MLOps e LLMOps", "MLOps and LLMOps",
     "From models to production.", "orca", "orca", "Acrílico gravado a laser", "Laser-engraved acrylic", "/orca-ml/",
     "Na Estação Pelágica, modelos de IA cuidam de baleias, navios, marés e sensores do mar. Com a orca Orca, você coloca e mantém esses modelos no ar: contratos de dados, experimentos honestos, registro, serving, canary, monitoramento, drift, RAG, avaliação de LLMs, custo e incidentes, em 8 simuladores de verdade. São 12 conveses, 36 missões e um projeto final.",
     "At the Pelagic Station, AI models look after whales, ships, tides and sea sensors. With Orca the orca, you put those models into production and keep them there: data contracts, honest experiments, registry, serving, canary releases, monitoring, drift, RAG, LLM evaluation, cost and incidents, in 8 real simulators. 12 decks, 36 missions and a final project."),
    # nº 8 no portfólio oficial; jogável com os 12 mundos desde 25/12/2026
    ("ant-api", "Ant.api", "#2e2a1c", "#e7b04a", "#f6eedb", "Back-end e APIs", "Back-end and APIs",
     "Small requests. Powerful systems.", "saúva", "leafcutter ant", "Areia colorida entre vidros", "Coloured sand between glass", "/ant-api/",
     "Na Colônia Atlas, cada câmara do formigueiro é um serviço e cada túnel, uma chamada. Com a saúva Ada, você atende os pedidos das estações vizinhas: HTTP, contratos, validação, idempotência, autenticação, cache, filas, webhooks, resiliência e versionamento, num servidor simulado e em oficinas de JavaScript conferidas por testes. São 12 mundos, 36 missões e um projeto final.",
     "In the Atlas Colony, every chamber of the anthill is a service and every tunnel is a call. With Ada the leafcutter ant, you serve the requests from the neighbouring stations: HTTP, contracts, validation, idempotency, authentication, caching, queues, webhooks, resilience and versioning, on a simulated server and in JavaScript workshops checked by tests. 12 worlds, 36 missions and a final project."),
    # nº 11 no portfólio oficial; jogável com os 12 mundos desde 24/12/2026
    ("koala-app", "Koala.app", "#17305a", "#ff8a6b", "#eef3fb", "Desenvolvimento mobile com Flutter", "Mobile development with Flutter",
     "Create for a mobile world.", "coala", "koala", "Feltro recortado e costurado", "Cut and stitched felt", "/koala-app/",
     "A vila de Kora precisa de apps para o dia a dia. Com a coala Koala, você escreve Dart de verdade no navegador e monta telas com Flutter: widgets, layout, estado, navegação, formulários, rede, dados locais, permissões, acessibilidade e loja, em 12 mundos, 37 missões e um projeto final.",
     "The village of Kora needs apps for everyday life. With Koala the koala, you write real Dart in the browser and build Flutter screens: widgets, layout, state, navigation, forms, network, local data, permissions, accessibility and the store, in 12 worlds, 37 missions and a final project."),
    # nº 10 no portfólio oficial; jogável com os 12 mundos desde 24/12/2026
    ("heron-arch", "Heron.arch", "#123c44", "#f1e6c8", "#eef5f4", "Arquitetura de software", "Software architecture",
     "Design systems that last.", "garça-moura", "cocoi heron", "Planta azul (cianotipia)", "Blueprint (cyanotype)", "/heron-arch/",
     "Em Atrium, Reservas caiu e levou Pagamentos e Avisos junto. Com a garça Heron, você redesenha a cidade de serviços: requisitos de qualidade, dependências, SOLID, padrões, camadas e hexágono, DDD, dados, microsserviços, escala, ADRs e resiliência, com laboratórios que simulam a operação. São 12 mundos, 36 missões e um projeto final.",
     "In Atrium, Bookings went down and took Payments and Notices with it. With Heron the heron, you redesign the city's services: quality attributes, dependencies, SOLID, patterns, layers and hexagon, DDD, data, microservices, scale, ADRs and resilience, with labs that simulate operations. 12 worlds, 36 missions and a final project."),
    # nº 34 no portfólio oficial (decisão 0031); jogável com os 10 mundos desde 24/12/2026
    ("weaver-hub", "Weaver.hub", "#2b2418", "#d9a55b", "#f5ecd9", "GitHub para iniciantes", "GitHub for beginners",
     "Build together.", "tecelão-mascarado", "masked weaver", "Stop motion de palha, fibras e barro", "Straw, fibre and clay stop motion", "/weaver-hub/",
     "A colônia de tecelões cuida de um guia do bairro que muita gente usa. Com o Weaver, você aprende GitHub num repositório simulado: commits, README, issues, quadro, branches, pull requests, revisão, conflitos, forks, licenças, Pages, Actions e releases, em 10 mundos, 40 missões e um projeto final.",
     "The weaver colony looks after a neighbourhood guide that many people use. With Weaver, you learn GitHub in a simulated repository: commits, README, issues, boards, branches, pull requests, reviews, conflicts, forks, licences, Pages, Actions and releases, in 10 worlds, 40 missions and a final project."),
    # nº 9 no portfólio oficial; jogável com os 12 mundos desde 25/12/2026
    ("gecko-test", "Gecko.test", "#1d2a22", "#e9b54a", "#f2ead8", "Testes e qualidade de software", "Software testing and quality",
     "Find it. Fix it. Prove it.", "lagartixa-de-parede", "house gecko", "Risografia em quatro cores", "Four-colour risograph", "/gecko-test/",
     "Produtos chegam ao Instituto Prisma com sintomas vagos. Com a lagartixa Gecko, você reproduz a falha, escreve testes que rodam de verdade contra o código e os mutantes, e prova a correção: classes e fronteiras, dublês, contratos, jornada, mutação, desempenho, confiabilidade e liberação. 12 mundos e o projeto final.",
     "Products reach the Prisma Institute with vague symptoms. With Gecko the house gecko, you reproduce the failure, write tests that really run against the code and its mutants, and prove the fix: classes and boundaries, test doubles, contracts, journeys, mutation, performance, reliability and release. 12 worlds and a final project."),
    # nº 40 no portfólio oficial (decisão 0032); jogável com os 14 mundos desde 23/12/2026
    ("termite-cicd", "Termite.cicd", "#2b1a13", "#efb02e", "#f7ead6", "DevOps e CI/CD", "DevOps and CI/CD",
     "Build. Test. Deploy. Repeat.", "cupim", "termite", "Diorama industrial isométrico", "Isometric industrial diorama", "/termite-cicd/",
     "Dentro de um cupinzeiro do Cerrado, você e o cupim Termite constroem a esteira que leva cada mudança até as pessoas: build, testes, contêineres, publicação aos poucos, Kubernetes, Terraform, alertas, rollback e segurança. São 14 mundos e um projeto final, do zero e em simulação.",
     "Inside a termite mound in the Brazilian Cerrado, you and Termite build the line that carries each change to people: builds, tests, containers, gradual releases, Kubernetes, Terraform, alerts, rollback and security. 14 worlds and a final project, from zero and fully simulated."),
    # nº 42 no portfólio oficial (decisão 0039); jogável com os 12 mundos desde 29/12/2026
    ("collie-dev", "Collie.dev", "#1b3a33", "#f8d568", "#f6f2e6", "Programar com agentes de IA", "Coding with AI agents",
     "Brief it. Check it. Own it.", "border collie", "border collie", "Giz em lousa", "Chalk on blackboard", "/collie-dev/",
     "Na Fazenda Lousa, o Ajudante é uma IA: escreve código em segundos e quase sempre parece certo. Com a Collie, uma border collie, você aprende a pedir com clareza, ler o diff, exigir prova e dizer não. Tem contexto, testes, depuração, código antigo, permissões, instruções escondidas e custo. São 12 mundos, 36 missões com Python no navegador e um projeto final. É preciso saber o básico de Python.",
     "At Slate Farm, the Helper is an AI: it writes code in seconds and almost always looks right. With Collie, a border collie, you learn to ask clearly, read the diff, demand proof and say no. It covers context, tests, debugging, legacy code, permissions, hidden instructions and cost. 12 worlds, 36 missions with Python in the browser and a final project. You need basic Python."),
    # nº 43 no portfólio oficial (decisão 0040); jogável com os 12 mundos desde 29/12/2026
    ("eel-grid", "Eel.grid", "#22393c", "#f2b522", "#fbf8ee", "Energia elétrica e redes inteligentes", "Electricity and smart grids",
     "Sense it. Store it. Share it.", "poraquê", "electric eel", "Móbile de metal pintado", "Painted-metal mobile", "/eel-grid/",
     "Em Igapó Claro a luz falta quando todo mundo chega em casa. Com o Eel, um poraquê, você descobre para onde vai cada quilowatt-hora e monta, em simulação, a energia da vila: conta de luz, proteção, circuitos, painel solar, bateria, pico, previsão e uma microrrede que segue sozinha quando a linha cai. São 12 mundos, 36 missões e um projeto final, do zero. Nenhuma missão pede para mexer em instalação de verdade.",
     "In Igapó Claro the lights fail when everyone gets home. With Eel, an electric eel, you find out where each kilowatt-hour goes and build the village's energy in simulation: the bill, protection, circuits, solar panels, batteries, peak demand, forecasting and a microgrid that keeps going when the line drops. 12 worlds, 36 missions and a final project, from zero. No mission asks you to touch a real installation."),
    # nº 44 no portfólio oficial (decisão 0042); jogável com os 12 mundos desde 29/12/2026
    ("starling-vec", "Starling.vec", "#2a2829", "#e6e0d2", "#f6f3ea", "Bancos de dados vetoriais", "Vector databases",
     "Measure less. Miss little. Know why.", "estorninho", "starling", "Sumi-ê, pintura a tinta", "Sumi-e ink painting", "/starling-vec/",
     "Um texto vira uma lista de números, e o banco vetorial devolve os que ficaram mais perto. No papel de tinta do estorninho Starling, você mede à mão, vê 384 dimensões enganarem a intuição e abre os índices por dentro: IVF, HNSW, quantização e pgvector. Tudo com buscas de verdade em 624 textos. São 12 mundos, 36 missões e um projeto final, com Python e SQL no navegador.",
     "A text becomes a list of numbers, and the vector database returns the ones that landed closest. On Starling the starling's ink paper, you measure by hand, watch 384 dimensions fool your intuition and open the indexes up: IVF, HNSW, quantization and pgvector. All with real searches over 624 texts. 12 worlds, 36 missions and a final project, with Python and SQL in the browser."),
    # nº 47 no portfólio oficial (decisão 0046); jogável com os 12 mundos desde 29/12/2026
    ("platypus-bio", "Platypus.bio", "#35215a", "#f2a7c8", "#faf5fb", "Bioinformática e DNA", "Bioinformatics and DNA",
     "Read it. Align it. Question it.", "ornitorrinco", "platypus", "Lâmina de microscópio corada", "Stained microscope slide", "/platypus-bio/",
     "O Museu do Riacho recebeu caixas de lâminas sem etiqueta e milhões de letras A, C, G e T. Com o Platypus, um ornitorrinco, você lê o DNA, traduz em proteína, mede a qualidade das leituras, alinha com Needleman-Wunsch e Smith-Waterman, procura com BLAST, monta árvores e cuida de quem doou a amostra. São 12 mundos, 36 missões com sequências reais e Python no navegador, e um projeto final. Não precisa saber biologia.",
     "The Creek Museum received boxes of unlabelled slides and millions of letters A, C, G and T. With Platypus the platypus, you read DNA, translate it into protein, measure read quality, align with Needleman-Wunsch and Smith-Waterman, search with BLAST, build trees and look after the people who donated the sample. 12 worlds, 36 missions with real sequences and Python in the browser, and a final project. You don't need to know biology."),
    # nº 45 no portfólio oficial (decisão 0047); jogável com os 12 mundos desde 29/12/2026
    ("cat-q", "Cat.q", "#97341a", "#f6d696", "#fbf3e4", "Computação quântica", "Quantum computing",
     "Prepare. Interfere. Measure.", "gata frajola", "tuxedo cat", "Op art", "Op art", "/cat-q/",
     "No Observatório Listrado, a gata Cat não aceita metáfora no lugar de conta. Com ela você monta circuitos, desenha o que espera, mede mil vezes e descobre que possibilidades podem se cancelar. Vai do primeiro qubit ao emaranhamento, a Grover, Shor, ruído e criptografia pós-quântica, com Qiskit no navegador. São 12 mundos, 36 missões e um projeto final. Basta porcentagem e um pouco de lógica.",
     "At the Striped Observatory, Cat the cat won't take a metaphor in place of a sum. With her you build circuits, draw what you expect, measure a thousand times and find out that possibilities can cancel out. It goes from the first qubit to entanglement, Grover, Shor, noise and post-quantum cryptography, with Qiskit in the browser. 12 worlds, 36 missions and a final project. All you need is percentages and a little logic."),
    # nº 49 no portfólio oficial (decisão 0050); jogável com os 12 mundos desde 30/12/2026
    ("peacock-r", "Peacock.r", "#14305c", "#e0b04a", "#f7efdc", "Linguagem R e análise de dados", "R language and data analysis",
     "Load it. Tidy it. Tell it.", "pavão-azul", "Indian peafowl", "Papel marmorizado", "Marbled paper", "/peacock-r/",
     "No Ateliê Ocelo, cada folha de papel sai diferente, e os cadernos de vendas também. Com o Peacock, um pavão, você abre arquivos com vírgula trocada e acento quebrado, arruma com dplyr e tidyr, junta tabelas sem inventar dinheiro, desenha gráficos honestos com ggplot2, compara grupos com cautela e entrega um relatório que outra pessoa consegue refazer. São 12 mundos, 36 missões com R de verdade no navegador e um projeto final com dados de pinguins. Não precisa saber programar.",
     "At the Ocelo Workshop every sheet of paper comes out different, and so do the sales notebooks. With Peacock the peacock, you open files with swapped commas and broken accents, tidy them with dplyr and tidyr, join tables without inventing money, draw honest charts with ggplot2, compare groups with care and hand in a report someone else can redo. 12 worlds, 36 missions with real R in the browser and a final project with penguin data. No programming needed."),
    # nº 50 no portfólio oficial (decisão 0058); jogável com os 12 mundos desde 02/01/2027
    ("pangolin-db", "Pangolin.db", "#1f4a44", "#e0a074", "#faf8f2", "Bancos NoSQL: MongoDB, Redis, Cassandra e Neo4j", "NoSQL databases: MongoDB, Redis, Cassandra and Neo4j",
     "Shape it. Spread it. Trust it.", "pangolim", "pangolin", "Mosaico de pedras", "Stone mosaic", "/pangolin-db/",
     "No Mercado das Pedras, o tapete não cabe na mesma tabela do vaso, e cada pergunta pede um jeito de guardar. Com o Pangolin, um pangolim, você monta documentos, escreve consultas e vê quantas pedras cada uma virou, põe carrinho no bolso com prazo, organiza leituras em prateleiras, traça caminhos num grafo e derruba uma cidade para ver o que sobra de pé. Cada missão completa um mosaico. São 12 mundos, 37 missões com quatro bancos rodando no navegador e um projeto final. Ajuda saber um pouco de SQL.",
     "At the Stone Market the rug doesn't fit in the same table as the vase, and each question asks for its own way of storing. With Pangolin the pangolin, you build documents, write queries and see how many stones each one turned over, put a cart in your pocket with a deadline, arrange readings on shelves, trace paths in a graph and take a city down to see what stays up. Every mission completes a mosaic. 12 worlds, 37 missions with four databases running in the browser and a final project. Knowing a little SQL helps."),
    # nº 51 no portfólio oficial (decisão 0059); jogável com os 12 mundos desde 02/01/2027
    ("groundhog-cast", "Groundhog.cast", "#23395d", "#f2c14b", "#fcfaf3", "Séries temporais: Holt-Winters, ARIMA e Prophet", "Time series: Holt-Winters, ARIMA and Prophet",
     "Look back. Look ahead. Own the error.", "marmota", "groundhog", "Livro pop-up", "Pop-up book", "/groundhog-cast/",
     "Na vila de Seis Semanas, todo mundo quer saber o que vem: a padaria, o hotel, a usina. Com a Groundhog, uma marmota, você desenha a sua previsão, abre a cortina para ver o que aconteceu e mede o erro. Começa repetindo o último valor e chega a Holt-Winters, ARIMA, Prophet e LightGBM, sempre testando em várias datas e dizendo o tamanho da dúvida. São 12 mundos, 36 missões com Python no navegador, uma oficina para prever a sua própria série e um projeto final com os voos no Brasil. Ajuda saber um pouco de Python.",
     "In the village of Six Weeks everybody wants to know what comes next: the bakery, the hotel, the power plant. With Groundhog, you draw your own forecast, open the curtain to see what happened and measure the error. You start by repeating the last value and get to Holt-Winters, ARIMA, Prophet and LightGBM, always testing on several dates and saying how big the doubt is. 12 worlds, 36 missions with Python in the browser, a workshop to forecast your own series and a final project with Brazilian flights. Knowing a little Python helps."),
    # nº 52 no portfólio oficial (decisão 0060); jogável com os 12 mundos desde 02/01/2027
    ("lyrebird-nlp", "Lyrebird.nlp", "#3a2415", "#d9a05a", "#f5ecd9", "NLP e text mining: TF-IDF, sentimento, Word2Vec e BERT", "NLP and text mining: TF-IDF, sentiment, Word2Vec and BERT",
     "Hear it. Count it. Mean it.", "ave-lira", "lyrebird", "Tipos móveis", "Movable type", "/lyrebird-nlp/",
     "A Tipografia Eco recebe mais cartas do que alguém consegue ler. A Lyrebird, uma ave-lira, imita qualquer frase sem entender nenhuma, e quer mudar isso. Com ela você corta textos em pedaços, escreve expressões regulares, pesa palavras com TF-IDF, separa elogio de reclamação, encontra nomes e esconde os que são segredo, descobre temas e chega ao Word2Vec e ao BERT, sempre abrindo a gaveta dos erros. São 12 mundos, 36 missões com Python de verdade no navegador e um projeto final. Basta Python básico.",
     "The Eco Print Shop gets more letters than anyone can read. Lyrebird the lyrebird can imitate any sentence without understanding a single one, and wants to change that. Together you cut texts into pieces, write regular expressions, weigh words with TF-IDF, tell praise from complaint, find names and hide the private ones, uncover topics and reach Word2Vec and BERT, always opening the drawer of errors. 12 worlds, 36 missions with real Python in the browser and a final project. Basic Python is enough."),
    # nº 53 no portfólio oficial (decisão 0061); jogável com os 10 mundos desde 02/01/2027
    ("parrot-copy", "Parrot.copy", "#173f6b", "#fbcf3f", "#fffaf0", "Textos de tela: botões, erros, formulários e voz", "UX writing: buttons, errors, forms and voice",
     "Say it. Cut it. Test it.", "papagaio-verdadeiro", "turquoise-fronted amazon", "História em quadrinhos", "Printed comic strip", "/parrot-copy/",
     "Na Cidade Balão, todo botão diz “OK” e ninguém sabe se pagou ou se apagou. Com o Parrot, um papagaio que cansou de repetir sem explicar, você reescreve botões, avisos, formulários, mensagens de erro e más notícias. Cada texto roda numa tirinha: se ficou ambíguo, a história dá errado na sua frente. São 10 mundos e 30 missões para dizer, cortar e testar, uma oficina para os textos do seu próprio trabalho e um projeto final em que a regra do serviço muda no meio. Não precisa saber desenhar nem programar.",
     "In Balloon City every button says “OK”, and nobody knows whether they paid or deleted. With Parrot, who got tired of repeating without explaining, you rewrite buttons, notices, forms, error messages and bad news. Each text runs in a comic strip: if it's ambiguous, the story goes wrong right in front of you. 10 worlds and 30 missions to say it, cut it and test it, a workshop for the copy in your own work and a final project where the service's rule changes halfway. No drawing or coding needed."),
    # nº 54 no portfólio oficial (decisão 0062); jogável com os 12 mundos desde 02/01/2027
    ("magpie-rec", "Magpie.rec", "#2b2226", "#f2b62c", "#fffaf0", "Sistemas de recomendação: Apriori, filtragem colaborativa, SVD e ALS", "Recommender systems: Apriori, collaborative filtering, SVD and ALS",
     "Listen. Suggest. Leave room.", "pega-rabuda", "Eurasian magpie", "Capas de disco de vinil", "Vinyl record sleeves", "/magpie-rec/",
     "A loja Lado B tem discos demais, fregueses indecisos e uma vitrine que só mostra os mesmos sucessos. Com a Magpie, uma pega, você constrói o “você também pode gostar”: regras com Apriori, vizinhos de gosto, fatoração com SVD, ALS e BPR, duas torres, sequências e bandits. Cada ideia é medida contra a lista dos mais populares, e a pergunta volta sempre: quem ficou de fora? São 12 mundos, 36 missões com Python de verdade no navegador e um projeto final. Basta Python básico.",
     "The Lado B record shop has too many records, undecided customers and a window that only shows the same hits. With Magpie the magpie, you build the “you may also like”: rules with Apriori, neighbours in taste, factorisation with SVD, ALS and BPR, two towers, sequences and bandits. Every idea is measured against the most popular list, and one question keeps coming back: who was left out? 12 worlds, 36 missions with real Python in the browser and a final project. Basic Python is enough."),
    # nº 55 no portfólio oficial (decisão 0063); jogável com os 12 mundos desde 02/01/2027
    ("rat-rl", "Rat.rl", "#4a0f1d", "#f7c43a", "#fbeed0", "Aprendizado por reforço: Q-learning, SARSA, DQN e PPO", "Reinforcement learning: Q-learning, SARSA, DQN and PPO",
     "Try. Fail. Try better.", "rato", "rat", "Mesa de pinball", "Pinball table", "/rat-rl/",
     "Num fliperama antigo, doze mesas esperam alguém que as entenda. O Rat não sabe jogar nenhuma: ele tenta, erra e anota. Com ele você escolhe entre máquinas que não explicam nada, desenha a política com flechas, calcula quanto vale cada casa e treina agentes na hora com SARSA e Q-learning. Depois vêm DQN, PPO, planejamento com MCTS, recompensas que saem pela culatra e o RLHF, sempre comparando várias sementes com uma regra simples. São 12 mundos, 36 missões, Python de verdade no navegador e um projeto final na mesa que você desenhou. Basta Python básico.",
     "In an old arcade, twelve tables wait for someone to figure them out. Rat can't play any of them: he tries, fails and takes notes. With him you choose between machines that explain nothing, draw the policy with arrows, work out what each square is worth and train agents on the spot with SARSA and Q-learning. Then come DQN, PPO, planning with MCTS, rewards that backfire and RLHF, always comparing several seeds against a simple rule. 12 worlds, 36 missions, real Python in the browser and a final project on a table you drew. Basic Python is enough."),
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
    # nº 26 no portfólio oficial; jogável com os 12 mundos desde 26/12/2026
    ("chameleon-product", "Chameleon.product", "#24204a", "#7ad0b8", "#f4f1ff", "Gestão de produtos digitais", "Digital product management",
     "Discover. Build. Adapt.", "camaleão", "chameleon", "Colagem de papel recortado", "Cut-paper collage", "/chameleon-product/",
     "No Estúdio Furta-Cor, o camaleão Chameleon, a Bia e o Seu Joaquim ensinam a investigar antes de escolher o que construir: descoberta, mercado, estratégia, métricas, priorização com RICE, MVP, testes A/B, roadmap, economia da unidade e ética. São 12 mundos, 36 missões com quadros em que você faz as contas de verdade e um projeto final, do zero.",
     "At Studio Furta-Cor, Chameleon the chameleon, Bia and Seu Joaquim teach you to investigate before choosing what to build: discovery, market, strategy, metrics, RICE prioritization, MVPs, A/B tests, roadmaps, unit economics and ethics. 12 worlds, 36 missions with boards where you do the real maths, and a final project, from zero."),
    # nº 28 no portfólio oficial; jogável com os 12 mundos desde 26/12/2026
    ("lynx-ai", "Lynx.ai", "#1a1d3d", "#c3a6f2", "#f1edfb", "Uso crítico de IA", "Critical use of AI",
     "Think with AI. Decide for yourself.", "lince", "lynx", "Prensa tipográfica com hot-stamping", "Letterpress with hot-stamping", "/lynx-ai/",
     "Na Redação Boreal, nada vai para a página sem passar pela prova. Com a lince Lynx, editora-chefe, o pica-pau Caio e a Dra. Marta, você aprende a usar IA no trabalho sem abrir mão do julgamento: pedir com objetivo e critérios, dar o contexto certo, conferir números e fontes, proteger dados e decidir o que publicar. São 12 mundos, 36 missões com laboratórios e um projeto final, do zero.",
     "At the Boreal Newsroom, nothing reaches the page without going through the proof. With Lynx the lynx, editor-in-chief, Caio the woodpecker and Dr. Marta, you learn to use AI at work without giving up your own judgment: asking with a goal and criteria, giving the right context, checking numbers and sources, protecting data and deciding what to publish. 12 worlds, 36 missions with labs and a final project, from zero."),
    # nº 31 no portfólio oficial; jogável com os 12 mundos desde 26/12/2026
    ("capybara-digital", "Capybara.digital", "#2f3a2e", "#e08a5f", "#f3efe4", "Informática básica e vida digital segura", "Basic computer skills and safe digital life",
     "Everyone belongs in the digital world.", "capivara", "capybara", "Guache e lápis de cor", "Gouache and coloured pencil", "/capybara-digital/",
     "Na vila de Igará, a capivara Capybara ajuda o Seu Tonho a perder o medo do computador e do celular: arquivos, internet, e-mail, documentos, planilhas, nuvem, senhas, serviços públicos, golpes, checagem de notícias e IA, em aparelhos simulados. São 12 mundos, 36 missões e um projeto final, do zero.",
     "In the village of Igará, Capybara the capybara helps Seu Tonho lose his fear of computers and phones: files, the internet, email, documents, spreadsheets, the cloud, passwords, public services, scams, fact-checking and AI, on simulated devices. 12 worlds, 36 missions and a final project, from zero."),
    # nº 32 no portfólio oficial; jogável com os 12 mundos desde 26/12/2026
    # nº 56 no portfólio oficial (decisão 0064); jogável com os 12 mundos desde 02/01/2027
    ("bat-a11y", "Bat.a11y", "#22324f", "#e3a084", "#fdfaf2", "Acessibilidade digital: HTML, teclado, ARIA e WCAG 2.2", "Digital accessibility: HTML, keyboard, ARIA and WCAG 2.2",
     "Listen. Feel. Open the way.", "morcega frugívora", "fruit-eating bat", "Papel com relevo", "Embossed paper", "/bat-a11y/",
     "Na Gruta, cinco moradores tentam comprar o mesmo ingresso, e nem todos conseguem terminar. Com a Bat, uma morcega que se guia pelo eco, você acha a barreira e conserta a página de verdade: HTML semântico, contraste, teclado, textos alternativos, formulários, ARIA, legendas e linguagem simples. Cada conserto passa por quatro provas: ver, usar só o teclado, ouvir a leitura e ampliar a tela. São 12 mundos, 36 missões, com ou sem código, uma oficina para testar a sua própria página e um projeto final.",
     "In the Cave, five residents try to buy the same ticket, and some of them can't finish. With Bat, who finds her way by echo, you track down the barrier and fix a real page: semantic HTML, contrast, keyboard, alt text, forms, ARIA, captions and plain language. Each fix goes through four passages: see it, use only the keyboard, hear it read and zoom in. 12 worlds, 36 missions, with or without code, a workshop to test your own page and a final project."),
    ("otter-ops", "Otter.ops", "#163a5c", "#f5c842", "#eef4fa", "Gestão de projetos e operações", "Project and operations management",
     "Plan. Improve. Deliver.", "lontra", "otter", "Diorama de papel sobre carta náutica", "Paper diorama on a nautical chart", "/otter-ops/",
     "No porto de Luma, a lontra Otter pergunta “o que acontece se isso atrasar?”, mas o plano é seu. Com o Davi e a Mestra Iara, você reforma o Cais 3 e depois melhora o balcão de cargas e passageiros: escopo, EAP, caminho crítico, recursos, riscos, Scrum, Kanban, processos, Lean, qualidade, gargalos e indicadores. São 12 mundos, 36 missões com dez aparelhos de gestão simulados e um projeto final, do zero.",
     "In the port of Luma, Otter the otter asks “what happens if this slips?”, but the plan is yours. With Davi and Captain Iara, you renovate Pier 3 and then improve the cargo and passenger counter: scope, WBS, critical path, resources, risk, Scrum, Kanban, processes, Lean, quality, bottlenecks and indicators. 12 worlds, 36 missions with ten simulated management tools and a final project, from zero."),
    # nº 41 no portfólio oficial (decisão 0038); jogável com os 10 mundos desde 29/12/2026
    ("bear-price", "Bear.price", "#7d2230", "#f2bd4b", "#fff6e6", "Precificação", "Pricing",
     "Know the cost. Set the price. Bake again.", "urso-de-óculos", "spectacled bear", "Biscoito decorado com glacê", "Iced cookie", "/bear-price/",
     "A padaria vive cheia e no fim do mês falta dinheiro. Com o Gabriel, um urso-de-óculos padeiro, você descobre quanto cada produto custa e quanto cobrar: ficha técnica, contas do mês, perdas, margem, taxas, promoções e reajuste. São 10 mundos, 30 missões com bancada de contas e um projeto final, do zero. No Porão, o nível avançado, são mais 14 missões: elasticidade, teste de preço, pacotes, atacado e custo de oportunidade.",
     "The bakery is always full and the money is gone by the end of the month. With Gabriel, a spectacled bear and baker, you find out what each product costs and what to charge: recipe costing, monthly bills, waste, margin, fees, promotions and price rises. 10 worlds, 30 missions with a costing bench and a final project, from zero. The advanced level, in the Cellar, adds 14 missions: elasticity, price tests, bundles, wholesale and opportunity cost."),
    # nº 30 no portfólio oficial (decisões 0012, 0048 e 0051); jogável com os 12 mundos desde 29/12/2026
    ("honeybee-auto", "Honeybee.auto", "#22201d", "#e39b1b", "#f5f3ee", "Automação de processos", "Process automation",
     "Work smarter, together.", "abelha-europeia", "western honey bee", "Prancha técnica da colmeia", "Technical hive plate", "/honeybee-auto/",
     "Na Cooperativa Melia, a operária Honey não automatiza bagunça. Com ela, o Gui, a Dona Neide e a guarda Jade, você mapeia o processo antes de mexer, monta fluxos com gatilhos, regras e APIs, trata erro, retentativa e duplicidade, cuida de acesso e LGPD e mede se o ganho valeu. São 12 mundos, 36 missões com fluxos que rodam numa bancada, uma bancada livre e um projeto final, sem programar.",
     "At the Melia Cooperative, Honey the worker bee won't automate a mess. With her, Gui, Dona Neide and Jade the guard, you map the process before touching it, build flows with triggers, rules and APIs, handle errors, retries and duplicates, look after access and data protection and measure whether the gain was worth it. 12 worlds, 36 missions with flows that run on a workbench, a free workbench and a final project, with no coding."),
    # nº 38 no portfólio oficial (decisão 0031); jogável com os 10 mundos desde 29/12/2026
    ("bowerbird-viz", "Bowerbird.viz", "#1d2a4a", "#f2b84b", "#f3f0e6", "Visualização de dados", "Data visualization",
     "See it. Show it. Mean it.", "pássaro-cetim", "satin bowerbird", "Objetos reais fotografados de cima", "Real objects photographed from above", "/bowerbird-viz/",
     "Um pássaro-cetim enfeita a mesa com botões, laranjas e barbante até os dados contarem a verdade. Você escolhe a medida, a forma, a escala e o título, e um visitante diz o que entendeu. Se leu errado, a peça volta para a mesa. Tem John Snow, Nightingale, quipus, eixo cortado, margem de erro e uma mesa livre para os seus dados, em 10 mundos, 30 missões e um projeto final, sem programar.",
     "A satin bowerbird dresses the table with buttons, oranges and string until the data tells the truth. You choose the measure, the form, the scale and the title, and a visitor says what they understood. If they read it wrong, the piece goes back to the table. There is John Snow, Nightingale, quipus, cut axes, margins of error and a free table for your own data, across 10 worlds, 30 missions and a final project, with no coding."),
    # nº 46 no portfólio oficial (decisão 0044); jogável com os 12 mundos desde 29/12/2026
    ("sloth-invest", "Sloth.invest", "#2b4424", "#f0b95a", "#fffaf0", "Investimentos para iniciantes", "Investing for beginners",
     "Slow down. Compare. Hold on.", "preguiça-de-coleira", "maned sloth", "Amigurumi e crochê", "Amigurumi and crochet", "/sloth-invest/",
     "A Sloth, uma preguiça-de-coleira de crochê, não tem pressa. Com ela, a Dona Anta e o Zé Tico, você descobre quando ainda não é hora de investir e aprende a comparar: juros compostos, inflação, renda fixa, ações, fundos, previdência, taxas, impostos, quedas e golpes. No fim, escreve a política de investimento de uma família. São 12 mundos, 36 missões e dez bancadas de contas, do zero. O jogo não recomenda nenhum investimento.",
     "Sloth, a crocheted maned sloth, is in no hurry. With her, Dona Anta and Zé Tico, you find out when it isn't time to invest yet and learn to compare: compound interest, inflation, fixed income, stocks, funds, pensions, fees, taxes, downturns and scams. At the end you write a family's investment policy. 12 worlds, 36 missions and ten calculation benches, from zero. The game doesn't recommend any investment."),
    # nº 48 no portfólio oficial (decisão 0045); jogável com os 10 mundos desde 29/12/2026
    ("hedgehog-risk", "Hedgehog.risk", "#4b2d1d", "#efb845", "#fbf1dc", "Riscos, seguros e golpes", "Risk, insurance and scams",
     "Spot it. Size it. Shield it.", "ouriço-europeu", "European hedgehog", "Fio e alfinete", "String art", "/hedgehog-risk/",
     "Na Vila Alfinete, um telhado voa, uma mensagem promete dinheiro fácil e alguém liga dizendo ser do banco. Com o ouriço Hedgehog, a Dona Zilá e o Nico, você mede o que pode dar errado e decide o que evitar, reduzir, dividir ou aceitar: reserva, seguros, apólice e franquia, golpe do Pix, pirâmide financeira, MED e cópia de segurança. São 10 mundos, 30 missões e cinco bancadas de contas, do zero. Quem caiu num golpe nunca leva a culpa.",
     "In Pin Village, a roof flies off, a message promises easy money and a caller claims to be from the bank. With Hedgehog, Dona Zilá and Nico, you size up what can go wrong and decide what to avoid, reduce, share or accept: savings buffers, insurance, policies and deductibles, Pix scams, pyramid schemes, getting money back and backups. 10 worlds, 30 missions and five calculation benches, from zero. Nobody who fell for a scam is ever blamed."),
    # nº 39 no portfólio oficial (decisão 0031); jogável com os 10 mundos desde 23/12/2026
    ("centipede-chain", "Centipede.chain", "#10285a", "#a9cdf2", "#f2f6fc", "Blockchain e registros distribuídos", "Blockchain and distributed ledgers",
     "Every link remembers.", "centopeia", "centipede", "Painel de azulejos azuis e brancos", "Blue and white tile panel", "/centipede-chain/",
     "Em Vila Azulejo, a centopeia Centipede guarda a história da vila em peças de azulejo, e cada peça leva a marca da anterior. Você aprende o que uma blockchain garante e o que não garante: registros, hash, blocos, rede, consenso, carteiras, contratos e casos reais no Brasil e no mundo. São 10 mundos, sem programar e sem dinheiro de verdade.",
     "In Tile Village, Centipede keeps the village's history in tiles, and each tile carries the mark of the one before. You learn what a blockchain guarantees and what it doesn't: ledgers, hashes, blocks, networks, consensus, wallets, contracts and real cases in Brazil and abroad. 10 worlds, no coding and no real money."),
]
# Jogos futuros: só o GDD conceitual, sem página nem ementa (decisão 0012). Cartões pequenos, sem link, fora da numeração.
# slug, nome, cor de fundo, cor de destaque, cor do texto, área pt/en, slogan, mascote pt/en, resumo pt/en
FUTUROS = [
]

# Categoria no portfólio (decisões 0012, 0031, 0032, 0038, 0039, 0040, 0042, 0044 e 0045): os demais futuros são Core Learning Games
FUTUROS_STUDIO = {"chameleon-product", "fox-fin", "capybara-digital", "penguin-money"}

# Jogos só com GDD que já têm o site da ementa no próprio repositório, em yucavalcante.com/<slug>/ (decisão 0019, revisada)
SITE_PROPRIO = set()

# Jogos do portfólio que por enquanto só têm o GDD, sem repositório nem ementa (decisão 0031): pôster "Em breve", sem link
SO_GDD = set()

# Estilo visual de cada jogo futuro (o mesmo da tabela do README), para o campo "Arte" do pôster
ESTILO_FUT = {
    "owl-bi": ("Infografia editorial", "Editorial infographics"),
}

# Próxima leva (decisões 0041, 0043 e 0057): só a ementa publicada em yucavalcante.com/<slug>/, sem número e fora da contagem da coleção.
# Aparecem no fim da trilha indicada, com "em breve" e link para a ementa; não têm pôster.
# trilha, slug, nome, cor de fundo, cor de destaque, cor do texto, área pt/en, slogan, mascote pt/en
PROXIMOS = [
    ("02", "rhino-class", "Rhino.class", "#1f2f5a", "#e0a93f", "#f5ecd7", "Java e orientação a objetos", "Java and object-oriented programming",
     "Stamp it. Dye it. Ship it.", "rinoceronte-de-java", "Javan rhinoceros"),
    ("02", "tamarin-cs", "Tamarin.cs", "#3d1a16", "#f0902f", "#fff6e0", "C# e criação de jogos", "C# and game making",
     "Cast it. Move it. Play it.", "mico-leão-dourado", "golden lion tamarin"),
    ("02", "cheetah-go", "Cheetah.go", "#14525e", "#eea93a", "#fffaf0", "Go (Golang) e concorrência", "Go (Golang) and concurrency",
     "Start small. Run many. Finish clean.", "guepardo", "cheetah"),
    ("02", "frog-kt", "Frog.kt", "#3a2247", "#f4cf70", "#fffaf0", "Kotlin e Android com Jetpack Compose", "Kotlin and Android with Jetpack Compose",
     "Sketch it. Tap it. Keep it.", "perereca-de-olhos-vermelhos", "red-eyed tree frog"),
    ("05", "dragonfly-cv", "Dragonfly.cv", "#1c5a6b", "#f0bd3c", "#f6ead0", "Visão computacional e robótica: OpenCV, YOLO, PID e SLAM", "Computer vision and robotics: OpenCV, YOLO, PID and SLAM",
     "See it. Judge it. Steer it.", "libélula", "dragonfly"),
    ("06", "dolphin-xr", "Dolphin.xr", "#0c5f6b", "#f2b8a8", "#fdf8ea", "Gêmeos digitais, RA e RV: Three.js e WebXR", "Digital twins, AR and VR: Three.js and WebXR",
     "Mirror it. Layer it. Step in.", "golfinho-rotador", "spinner dolphin"),
]

def pfut(f):
    """Pôster de um jogo futuro que já tem o site da ementa: mesma ficha dos outros, com "Ver ementa"."""
    slug, name, bg, acc, ink, apt, aen, slogan, mpt, men, rpt, ren = f
    ept, een = ESTILO_FUT.get(slug, ("Em definição", "To be defined"))
    return (slug, name, bg, acc, ink, apt, aen, slogan, mpt, men, ept, een, None, rpt, ren)


G = {g[0]: g for g in GAMES + STUDIO}
# Jogos futuros nas trilhas: mesmo formato das tuplas dos jogos, sem link (só o GDD por enquanto)
FUT = {f[0] for f in FUTUROS}
for f in FUTUROS:
    G[f[0]] = (f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[7], f[8], f[9], "", "", None, f[10], f[11])
PROX = {f[1] for f in PROXIMOS}
for f in PROXIMOS:
    G[f[1]] = (*f[1:], "", "", None, "", "")
# Portfólio oficial (decisões 0013, 0031, 0032, 0034, 0038, 0039, 0040, 0042, 0044 e 0045): Core Learning Games em 6 trilhas + Studio Experiences em 4 trilhas.
# Os 33 primeiros mantêm o número (01–23 Core, 24–33 Studio); os que entraram depois continuam a contagem (34 em diante).
PORTFOLIO = ["octopus-alg", "nautilus-math", "finch-stat", "bison-sys",
             "coral-py", "silk-web", "hermit-rs", "ant-api", "gecko-test", "heron-arch", "koala-app",
             "sepia-lab", "mole-sql", "beaver-flow", "raccoon-ml", "axolotl-dl", "orca-ml", "elephant-gov",
             "raven-sh", "tern-net", "mantis-sec", "falcon-cloud",
             "firefly-ino",
             "morpho-ux", "owl-bi", "chameleon-product", "fox-fin", "lynx-ai", "squirrel-sheet", "honeybee-auto", "capybara-digital", "otter-ops", "penguin-money",
             "weaver-hub", "armadillo-ts", "turtle-geo", "meerkat-bot",
             "bowerbird-viz", "centipede-chain", "termite-cicd",
             "bear-price", "collie-dev", "eel-grid", "starling-vec", "sloth-invest", "hedgehog-risk", "platypus-bio", "cat-q", "peacock-r", "pangolin-db", "groundhog-cast", "lyrebird-nlp", "parrot-copy", "magpie-rec", "rat-rl", "bat-a11y"]
# Números já combinados para jogos que chegam em paralelo: valem mesmo que um número anterior ainda não esteja na página (decisão 0044)
NUM_FIXO = {"sloth-invest": 46, "hedgehog-risk": 48, "platypus-bio": 47, "cat-q": 45, "peacock-r": 49, "pangolin-db": 50, "groundhog-cast": 51, "lyrebird-nlp": 52, "parrot-copy": 53, "magpie-rec": 54, "rat-rl": 55, "bat-a11y": 56}
NUM = {sl: NUM_FIXO.get(sl, k + 1) for k, sl in enumerate(PORTFOLIO)}
STUDIO_ALL = [sl for sl in PORTFOLIO if sl in {g[0] for g in STUDIO} | FUTUROS_STUDIO]
# As contagens dos textos da página saem daqui: jogo novo não pede mais trocar número à mão.
N_TOTAL, N_CORE, N_STUDIO, N_ULTIMO = len(PORTFOLIO), len(PORTFOLIO) - len(STUDIO_ALL), len(STUDIO_ALL), max(NUM.values())
GAMES.sort(key=lambda g: NUM[g[0]])
def icone(sl):
    return f"img/jogos/futuros/{sl}.svg" if sl in FUT | PROX else f"img/jogos/{sl}.svg"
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
               "bowerbird-viz": (340, 230), "rat-rl": (340, 240), "centipede-chain": (340, 230), "termite-cicd": (340, 240), "bear-price": (340, 250), "collie-dev": (340, 250), "eel-grid": (340, 240), "starling-vec": (340, 240), "sloth-invest": (340, 250), "platypus-bio": (340, 240), "cat-q": (340, 250), "peacock-r": (340, 240), "pangolin-db": (340, 240), "groundhog-cast": (340, 240), "lyrebird-nlp": (340, 240), "parrot-copy": (340, 240), "magpie-rec": (340, 240), "bat-a11y": (340, 240), "hedgehog-risk": (340, 240)}.items():
    ART[_s] = f"img/jogos/arte/{_s}-gravura.svg"
    ART_TAM[_s] = _t

# Jogos que ainda não são jogáveis, mas já têm site próprio com a ementa (yucavalcante.com/<repo>/)
EMENTA = {s: f"/{s}/" for s in ("morpho-ux",)}

LIVE = [g for g in GAMES if g[12]]
# futuros que estão no portfólio e ainda não começaram: com site da ementa ("Ver ementa") ou só com o GDD ("Em breve")
_FUT_VIS = [f for f in FUTUROS if f[0] in SITE_PROPRIO or f[0] in SO_GDD]
FUT_CORE = sorted((pfut(f) for f in _FUT_VIS if f[0] not in FUTUROS_STUDIO), key=lambda g: NUM[g[0]])
FUT_STUDIO = sorted((pfut(f) for f in _FUT_VIS if f[0] in FUTUROS_STUDIO), key=lambda g: NUM[g[0]])
LIVE_STUDIO = [g for g in STUDIO if g[12]]
# Studio: os que estão no ar primeiro, depois os que já têm ementa, dois por linha (pedido do usuário, 13/12)
STUDIO_GRADE = sorted(STUDIO, key=lambda g: NUM[g[0]]) + FUT_STUDIO
# Coleção: jogos das trilhas que ainda não são jogáveis, todos com site da ementa, em pôster grande, dois por linha
EMENTA_GRADE = sorted([g for g in GAMES if not g[12]] + FUT_CORE, key=lambda g: NUM[g[0]])  # jogos jogáveis: pôsteres grandes; com número ímpar, o último ocupa a linha toda

def poster(g):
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
    aw, ah = ART_TAM.get(slug, (400, 420))
    art = f'\n        <img class="art art-{slug}" src="{ART[slug]}" alt="" width="{aw}" height="{ah}" loading="lazy">' if slug in ART else ""
    return f'''      <article class="poster big" id="{slug}" style="--bg:{bg};--acc:{acc};--ink:{ink}">
        <div class="poster-top"><span class="no">{f"Nº {NUM[slug]:02d}" + (" · Studio" if slug in STUDIO_ALL else "")}</span>{status}</div>{art}
        <img class="icon" src="{icone(slug)}" alt="" width="64" height="64" loading="lazy">
        <h3>{name.replace(".", ".<wbr>")}</h3>
        <p class="slogan" lang="en">{slogan}</p>
        {desc}
        <dl class="meta">
          <div>{T("Aprende", "Learn", "dt")}{T(apt, aen, "dd")}</div>
          <div>{T("Mascote", "Mascot", "dt")}{T(mpt, men, "dd")}</div>
          <div>{T("Arte", "Art", "dt")}{T(artpt, arten, "dd")}</div>
        </dl>
        <div class="poster-actions">{cta}</div>
      </article>'''


TRACKS = [
    ("01", "Fundamentos computacionais", "Computational foundations",
     "A base de tudo: algoritmos, matemática, estatística, como a máquina funciona por dentro e o que muda na computação quântica.",
     "The ground under everything: algorithms, math, statistics, how the machine works inside and what changes in quantum computing.",
     [["octopus-alg"], ["nautilus-math"], ["finch-stat"], ["bison-sys"], ["cat-q"]], [], "", ""),
    ("02", "Programação", "Programming",
     "Do primeiro script ao app no celular: Python, web, TypeScript, Rust e APIs.",
     "From your first script to a phone app: Python, the web, TypeScript, Rust and APIs.",
     [["coral-py"], ["silk-web"], ["armadillo-ts"], ["hermit-rs"], ["ant-api"], ["koala-app"]], [], "", ""),
    ("03", "Engenharia de software", "Software engineering",
     "Construir junto e com qualidade: colaboração, testes, arquitetura, entrega contínua e agentes de IA.",
     "Building together, and building well: collaboration, testing, architecture, continuous delivery and AI agents.",
     [["weaver-hub"], ["gecko-test"], ["heron-arch"], ["termite-cicd"], ["collie-dev"]], [], "", ""),
    ("04", "Dados", "Data",
     "Perguntar, guardar de vários jeitos, analisar, prever, mover, mapear, governar, procurar por sentido e ler o DNA: dados para decidir com confiança.",
     "Ask, store in many ways, analyse, forecast, move, map, govern, search by meaning and read DNA: data to decide with confidence.",
     [["sepia-lab"], ["mole-sql"], ["pangolin-db"], ["peacock-r"], ["groundhog-cast"], ["beaver-flow"], ["turtle-geo"], ["elephant-gov"], ["starling-vec"], ["platypus-bio"]], [], "", ""),
    ("05", "Inteligência artificial", "Artificial intelligence",
     "Do modelo clássico à leitura de textos, à recomendação, às redes neurais, aos agentes que aprendem tentando, à produção e a aplicações de IA que dá para confiar.",
     "From classic models to reading text, recommendation, neural networks, agents that learn by trying, production and AI applications you can trust.",
     [["raccoon-ml"], ["lyrebird-nlp"], ["magpie-rec"], ["axolotl-dl"], ["rat-rl"], ["orca-ml"], ["meerkat-bot"]], [], "", ""),
    ("06", "Infraestrutura, segurança e dispositivos", "Infrastructure, security and devices",
     "Do terminal à nuvem, do circuito à rede elétrica: sistemas, redes, defesa, objetos conectados e energia.",
     "From the terminal to the cloud, from the circuit board to the power grid: systems, networks, defense, connected things and energy.",
     [["raven-sh"], ["tern-net"], ["mantis-sec"], ["falcon-cloud"], ["firefly-ino"], ["eel-grid"]], [], "", ""),
]
# Trilhas das Studio Experiences (decisão 0034): os Studio em quatro trilhas (a de Finanças cresceu com as decisões 0038, 0044 e 0045), do mais fácil ao mais avançado.
# Continuam sem pré-requisitos; a trilha só sugere uma ordem.
TRACKS_STUDIO = [
    ("07", "Trabalho digital", "Digital work",
     "O computador a seu favor: do básico do dia a dia à IA no trabalho e às tarefas que se fazem sozinhas.",
     "Make the computer work for you: from everyday basics to AI at work and tasks that run themselves.",
     [["capybara-digital"], ["lynx-ai"], ["honeybee-auto"]], [], "", ""),
    ("08", "Análise e visualização", "Analysis and visualization",
     "Da planilha ao painel: organizar números, mostrar o que eles dizem e acompanhar o que importa.",
     "From spreadsheet to dashboard: organise numbers, show what they say and track what matters.",
     [["squirrel-sheet"], ["bowerbird-viz"], ["owl-bi"]], [], "", ""),
    ("09", "Produto e design", "Product and design",
     "Da tela ao lançamento: desenhar para pessoas, escolher as palavras, abrir a porta para todo mundo, decidir o que construir e levar o projeto até o fim.",
     "From screen to launch: design for people, choose the words, open the door to everyone, decide what to build and see the project through.",
     [["morpho-ux"], ["parrot-copy"], ["bat-a11y"], ["chameleon-product"], ["otter-ops"]], [], "", ""),
    ("10", "Finanças", "Finance",
     "Do seu dinheiro ao preço do que você vende, aos investimentos, à proteção contra riscos e golpes, às contas das empresas e às novas formas de registrar valor.",
     "From your own money to pricing what you sell, investing, guarding against risks and scams, company finance and new ways of recording value.",
     [["penguin-money"], ["bear-price"], ["sloth-invest"], ["hedgehog-risk"], ["fox-fin"], ["centipede-chain"]], [], "", ""),
]
TODAS = TRACKS + TRACKS_STUDIO


RESUMO = {
    "01": ("Pensar em passos e no custo de cada um, a matemática por trás de dados e IA (conjuntos, vetores, matrizes, grafos), estatística para lidar com a incerteza, como bits viram um processador e como qubits interferem e são medidos.",
           "Thinking in steps and what each one costs, the math behind data and AI (sets, vectors, matrices, graphs), statistics to handle uncertainty, how bits become a processor and how qubits interfere and get measured.",
           "A uma base que serve a todas as outras trilhas: entender por que o código funciona, e não só que funciona.",
           "A foundation for every other track: understanding why code works, not just that it does."),
    "02": ("Programar em Python, construir páginas com HTML, CSS e JavaScript, tipos com TypeScript e interfaces com React, Rust e segurança de memória, APIs e apps para celular.",
           "Programming in Python, building pages with HTML, CSS and JavaScript, types with TypeScript and interfaces with React, Rust and memory safety, APIs and mobile apps.",
           "A escrever software que funciona, do primeiro script a um app no celular.",
           "Writing software that works, from your first script to a phone app."),
    "03": ("Trabalhar em equipe no GitHub (issues, pull requests, revisão), testar e provar que a correção resolve, desenhar a arquitetura, automatizar a entrega com CI/CD e programar com agentes de IA sem perder o controle.",
           "Working as a team on GitHub (issues, pull requests, review), testing and proving that a fix works, designing the architecture, automating delivery with CI/CD and coding with AI agents without losing control.",
           "A entregar software que dura: revisado, testado, bem desenhado e publicado sem susto.",
           "Shipping software that lasts: reviewed, tested, well designed and released without surprises."),
    "04": ("Formular perguntas e ler dados com senso crítico, consultar bancos com SQL, modelar e escolher bancos NoSQL, analisar e apresentar dados com R, prever séries temporais e medir o erro, montar pipelines confiáveis, analisar mapas com Python, governar a qualidade e a privacidade dos dados, abrir por dentro a busca em bancos vetoriais e analisar sequências de DNA.",
           "Asking questions and reading data critically, querying databases with SQL, modelling and choosing NoSQL databases, analysing and presenting data with R, forecasting time series and measuring the error, building reliable pipelines, analysing maps with Python, governing data quality and privacy, opening up how vector database search works and analysing DNA sequences.",
           "A transformar dados brutos em decisões que dá para defender.",
           "Turning raw data into decisions you can stand behind."),
    "05": ("Machine learning clássico e validação, análise de textos com TF-IDF, sentimento e BERT, sistemas de recomendação com SVD e ALS, redes neurais e transformers, aprendizado por reforço com Q-learning, DQN e PPO, levar modelos e LLMs à produção e construir assistentes com busca em documentos, ferramentas e agentes.",
           "Classic machine learning and validation, text analysis with TF-IDF, sentiment and BERT, recommender systems with SVD and ALS, neural networks and transformers, reinforcement learning with Q-learning, DQN and PPO, taking models and LLMs to production and building assistants with document search, tools and agents.",
           "A criar IA que funciona fora do laboratório, medindo quando ela acerta e quando não dá para confiar.",
           "Building AI that works outside the lab, measuring when it is right and when it can't be trusted."),
    "06": ("Terminal Linux e Git, como as redes levam cada mensagem, defesa contra ataques e resposta a incidentes, nuvem e sistemas distribuídos, circuitos, sensores e IoT com Arduino e ESP32, e energia elétrica, da conta de luz à microrrede.",
           "The Linux terminal and Git, how networks carry every message, defending against attacks and responding to incidents, cloud and distributed systems, circuits, sensors and IoT with Arduino and ESP32, and electricity, from the power bill to the microgrid.",
           "A manter serviços no ar, seguros e resilientes, da nuvem à rede elétrica que mantém tudo ligado.",
           "Keeping services up, secure and resilient, from the cloud to the power grid that keeps everything on."),
}
# números por extenso para as contagens calculadas a partir dos dados (até os 30 jogos das trilhas)

RESUMO.update({
    "07": ("Usar o computador e a internet com segurança, organizar arquivos e contas, usar IA no trabalho com bons pedidos e conferência, e automatizar tarefas repetidas sem programar.",
           "Using the computer and the internet safely, organising files and accounts, using AI at work with good prompts and checking, and automating repeated tasks without coding.",
           "A trabalhar com mais autonomia e menos tarefa manual, sabendo quando confiar na máquina.",
           "Working more independently and with less manual work, knowing when to trust the machine."),
    "08": ("Montar planilhas que não quebram, escolher a visualização que conta a história certa sem enganar, e modelar dados e indicadores em painéis de BI.",
           "Building spreadsheets that don't break, choosing the chart that tells the right story without misleading, and modelling data and indicators in BI dashboards.",
           "A transformar números soltos em respostas que outras pessoas entendem e usam.",
           "Turning loose numbers into answers other people understand and use."),
    "09": ("Pesquisar pessoas e desenhar interfaces, testar protótipos, escrever textos de tela claros e testá-los com leitores, tornar páginas acessíveis segundo a WCAG 2.2, priorizar o que construir com métricas de produto, e planejar e acompanhar projetos com prazos e riscos.",
           "Researching people and designing interfaces, testing prototypes, writing clear interface copy and testing it with readers, making pages accessible under WCAG 2.2, prioritising what to build with product metrics, and planning and tracking projects with deadlines and risks.",
           "A levar uma ideia do rascunho à entrega, com usuário no centro e projeto sob controle.",
           "Taking an idea from sketch to delivery, with the user at the centre and the project under control."),
    "10": ("Orçamento, juros e crédito; investir com calma, comparando risco, taxa e imposto; riscos do dia a dia, seguros e defesa contra golpes; custo, margem e preço de venda; demonstrações financeiras, fluxo de caixa e valuation; e o que uma blockchain garante e o que não garante.",
           "Budgeting, interest and credit; patient investing, comparing risk, fees and tax; everyday risks, insurance and spotting scams; cost, margin and selling price; financial statements, cash flow and valuation; and what a blockchain guarantees and what it doesn't.",
           "A decidir com números, da sua vida financeira ao valor de uma empresa, sem cair em promessa fácil.",
           "Deciding with numbers, from your own finances to what a company is worth, without falling for easy promises."),
})
THEME = {"01": ("ceu", "Céu noturno", "Night sky"), "02": ("floresta", "Floresta", "Forest"), "03": ("savana", "Savana dourada", "Golden savanna"), "04": ("oceano", "Oceano", "Ocean"), "05": ("circuito", "Clareira de Lúmen", "Lúmen glade"), "06": ("campo", "Campo ao entardecer", "Meadow at dusk"), "07": ("cidade", "Cidade amanhecendo", "City at dawn"), "08": ("outono", "Bosque de outono", "Autumn woods"), "09": ("jardim", "Estufa tropical", "Tropical greenhouse"), "10": ("grafico", "Livro-caixa", "Ledger")}


RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def parada(sl):
    """Um jogo na lista da trilha. O planeta (js/planeta.js) lê esta mesma lista: nome, link e figura."""
    g = G[sl]
    live = g[12] is not None
    href = g[12] if live else f"/{sl}/" if sl in PROX or sl in SITE_PROPRIO else "#" + sl
    recorte = f"img/planeta/{sl}.webp"
    tem = os.path.exists(os.path.join(RAIZ, recorte))
    fig = f'<img src="{recorte if tem else icone(sl)}" alt="" loading="lazy" decoding="async"{"" if tem else " data-icone"}>'
    return f'''<li><a href="{href}"{"" if live else ' class="em-breve"'}><span class="tr-fig">{fig}</span><span class="tr-txt"><b>{g[1]}</b>{T(g[5].split(":")[0], g[6].split(":")[0], "small")}</span>{T("Jogar", "Play", "em") if live else T("Em breve", "Coming soon", "em")}</a></li>'''

# nomes curtos para os botões do planeta
CURTO = {"01": ("Fundamentos", "Foundations"), "06": ("Infra e segurança", "Infra and security")}

def track(t):
    num, tpt, ten, dpt, den, route, *_ = t
    jogos = [sl for r in route for sl in r] + [f[1] for f in PROXIMOS if f[0] == num]
    vivos = sum(1 for sl in jogos if G[sl][12]); vem = len(jogos) - vivos
    cpt, cen = CURTO.get(num, (tpt, ten))
    nome = ("Trilha Studio", "Studio track") if int(num) > 6 else ("Trilha", "Track")
    conta = (f"{nome[0]} {int(num)} · {vivos} no ar" + (f" e {vem} em breve" if vem else ""),
             f"{nome[1]} {int(num)} · {vivos} live" + (f" and {vem} coming soon" if vem else ""))
    return f'''      <li class="track" id="trilha-{num}" data-curto-pt="{html.escape(cpt)}" data-curto-en="{html.escape(cen)}">
        {T(*conta, "p", "tr-n")}
        {T(tpt, ten, "h3")}
        {T(dpt, den, "p", "tr-s")}
        <ul class="tr-jogos">
          {(chr(10) + "          ").join(parada(sl) for sl in jogos)}
        </ul>
        <details class="tr-mais"><summary>{T("O que você aprende", "What you learn", "span")}</summary><div>{T(RESUMO[num][0], RESUMO[num][1])}<h4 data-pt="Aonde você chega" data-en="Where you get">Aonde você chega</h4>{T(RESUMO[num][2], RESUMO[num][3])}</div></details>
      </li>'''

MARK = '''<svg class="mark" viewBox="-2 -2 68 68" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17 8c-6 0-8 3-8 8v8c0 4-2 6-5 8 3 2 5 4 5 8v8c0 5 2 8 8 8"/><path d="M47 8c6 0 8 3 8 8v8c0 4 2 6 5 8-3 2-5 4-5 8v8c0 5-2 8-8 8"/></g><path d="M32 34c-5.5 0-10 5.5-10 10 0 3.6 2.6 5.5 5.4 5.5 1.9 0 3-.9 4.6-.9s2.7.9 4.6.9c2.8 0 5.4-1.9 5.4-5.5 0-4.5-4.5-10-10-10z" fill="currentColor"/><ellipse cx="21.5" cy="28" rx="3.4" ry="4.4" transform="rotate(-25 21.5 28)" fill="#ff5a3c"/><ellipse cx="28" cy="20.5" rx="3.4" ry="4.6" transform="rotate(-8 28 20.5)" fill="#b4a9f0"/><ellipse cx="36" cy="20.5" rx="3.4" ry="4.6" transform="rotate(8 36 20.5)" fill="#7fc4c0"/><ellipse cx="42.5" cy="28" rx="3.4" ry="4.4" transform="rotate(25 42.5 28)" fill="#e8c46a"/></svg>'''

ENGINE = [
    ("Código de verdade", "Real code", "Python e JavaScript rodam no próprio navegador, sem instalar nada.", "Python and JavaScript run right in your browser, nothing to install."),
    ("Erro vira explicação", "Mistakes become lessons", "Pistas em três níveis e feedback que mostra o porquê, sem vidas e sem relógio.", "Three levels of hints and feedback that shows why, with no lives and no timer."),
    ("Revisão no momento certo", "Review at the right time", "Revisão espaçada traz de volta o que você já viu, antes de esquecer.", "Spaced review brings back what you've seen before you forget it."),
    ("Seu ritmo, seu progresso", "Your pace, your progress", "A primeira missão é livre. Depois, entre com uma conta grátis, a mesma em todos os jogos, e continue em qualquer aparelho. Funciona offline.", "The first mission is open. After that, sign in with one free account for all games and continue on any device. Works offline."),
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

# capa: um botão por trilha e um para o Studio (a fileira de ícones não cabe com tantos jogos)
TAG = {"cidade": "#ffc2a8", "outono": "#f3b26b", "jardim": "#a8e6c4", "savana": "#f0c27a", "grafico": "#f2c76b", "ceu": "#c9b8ff", "floresta": "#b9d7a6", "oceano": "#9fe0f0", "campo": "#ffcf95", "circuito": "#e8ff7a"}
_ICON = {"01": "octopus-alg", "02": "coral-py", "03": "weaver-hub", "04": "sepia-lab", "05": "axolotl-dl", "06": "raven-sh", "07": "capybara-digital", "08": "squirrel-sheet", "09": "morpho-ux", "10": "penguin-money"}
icons_strip = "".join(f'<a class="atalho" href="#trilha-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><img src="{icone(_ICON[t[0]])}" alt="" width="28" height="28"><span class="atalho-n">{t[0]}</span>{T(t[1], t[2], "span", "atalho-t")}</a>' for t in TRACKS) + \
    "".join(f'<a class="atalho" href="#trilha-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><img src="{icone(_ICON[t[0]])}" alt="" width="28" height="28"><span class="atalho-n">{t[0]}</span>{T(t[1], t[2], "span", "atalho-t")}</a>' for t in TRACKS_STUDIO)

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

# ---------- as ilhas (decisão 0052): uma por trilha, com todos os jogos à vista e o assunto escrito antes do nome ----------
# assunto na placa do jogo, em poucas palavras de quem ainda não conhece a área; jogo sem linha aqui usa a área dele
ASSUNTO = {
    "coral-py": ("Python", "Python"),
    "silk-web": ("Criar sites", "Build websites"),
    "koala-app": ("Criar apps", "Build apps"),
    "armadillo-ts": ("TypeScript e React", "TypeScript and React"),
    "ant-api": ("Back‑end e APIs", "Back end and APIs"),
    "hermit-rs": ("Rust", "Rust"),
    "capybara-digital": ("Informática básica", "Computer basics"),
    "lynx-ai": ("Usar IA com critério", "Using AI wisely"),
    "honeybee-auto": ("Automação", "Automation"),
    "squirrel-sheet": ("Excel e planilhas", "Excel and spreadsheets"),
    "bowerbird-viz": ("Gráficos", "Charts"),
    "owl-bi": ("BI e painéis", "BI and dashboards"),
    "penguin-money": ("Educação financeira", "Personal finance"),
    "sloth-invest": ("Investimentos", "Investing"),
    "hedgehog-risk": ("Seguros e golpes", "Insurance and scams"),
    "bear-price": ("Formar preços", "Setting prices"),
    "fox-fin": ("Modelos financeiros", "Financial models"),
    "centipede-chain": ("Blockchain", "Blockchain"),
    "octopus-alg": ("Algoritmos", "Algorithms"),
    "nautilus-math": ("Matemática", "Math"),
    "finch-stat": ("Estatística", "Statistics"),
    "bison-sys": ("Computador por dentro", "Inside the computer"),
    "cat-q": ("Computação quântica", "Quantum computing"),
    "sepia-lab": ("Lógica e dados", "Logic and data"),
    "mole-sql": ("SQL", "SQL"),
    "beaver-flow": ("Engenharia de dados", "Data engineering"),
    "turtle-geo": ("Mapas com Python", "Maps with Python"),
    "elephant-gov": ("Governança de dados", "Data governance"),
    "starling-vec": ("Bancos vetoriais", "Vector databases"),
    "platypus-bio": ("DNA no computador", "DNA by computer"),
    "raccoon-ml": ("Machine learning", "Machine learning"),
    "axolotl-dl": ("Redes neurais", "Neural networks"),
    "meerkat-bot": ("Criar agentes de IA", "Build AI agents"),
    "orca-ml": ("IA em produção", "AI in production"),
    "weaver-hub": ("GitHub", "GitHub"),
    "collie-dev": ("Programar com IA", "Coding with AI"),
    "gecko-test": ("Testes", "Testing"),
    "heron-arch": ("Arquitetura", "Architecture"),
    "termite-cicd": ("DevOps", "DevOps"),
    "morpho-ux": ("UX e design de telas", "UX and screen design"),
    "parrot-copy": ("Textos de tela (UX writing)", "UX writing"),
    "bat-a11y": ("Acessibilidade digital", "Digital accessibility"),
    "chameleon-product": ("Gestão de produto", "Product management"),
    "otter-ops": ("Gestão de projetos", "Project management"),
    "mantis-sec": ("Segurança digital", "Digital security"),
    "tern-net": ("Redes", "Networks"),
    "raven-sh": ("Linux", "Linux"),
    "falcon-cloud": ("Nuvem", "Cloud"),
    "firefly-ino": ("Arduino", "Arduino"),
    "eel-grid": ("Energia elétrica", "Electric power"),
    "peacock-r": ("R para dados", "R for data"),
    "pangolin-db": ("Bancos NoSQL", "NoSQL databases"),
    "groundhog-cast": ("Previsão com dados", "Forecasting with data"),
    "rat-rl": ("Aprendizado por reforço", "Reinforcement learning"),
    "lyrebird-nlp": ("NLP e textos", "NLP and text"),
    "magpie-rec": ("Recomendação", "Recommender systems"),
}
# por trilha: frase curta pt/en e o cenário no alto da ilha (img/planeta/cenario/)
ILHA = {
    "01": ("Como o computador pensa", "How computers think", "montanha-1 observatorio-1 montanha-2"),
    "02": ("Criar sites, apps e programas", "Build sites, apps and programs", "pinheiro-1 pinheiro-2 pinheiro-1 pinheiro-2"),
    "03": ("Trabalhar com código em equipe", "Work with code as a team", "acacia-1 cupim-1 acacia-2"),
    "04": ("Guardar, buscar e entender dados", "Store, search and understand data", "palmeira-1 palmeira-2 palmeira-1"),
    "05": ("Como a IA funciona e como construir uma", "How AI works and how to build it", "selva-1 selva-2 selva-1"),
    "06": ("Internet, nuvem, segurança e eletrônica", "Internet, cloud, security and electronics", "turbina-1 torre-1 turbina-2"),
    "07": ("Para começar do zero", "Start from zero", "predio-1 predio-3 predio-2"),
    "08": ("Planilhas, gráficos e painéis", "Spreadsheets, charts and dashboards", "outono-1 outono-2 outono-1"),
    "09": ("Telas, produtos e projetos", "Screens, products and projects", "palmeira-1 estufa-1 palmeira-2"),
    "10": ("Dinheiro, preços e investimentos", "Money, prices and investing", "moedas-1 banco-1 pinheiro-1"),
}
# recorte de traço muito fino: o contorno de papel fica mais leve
FINO = {"lynx-ai", "otter-ops", "starling-vec"}
_vistos = []

def ilha(t):
    num = t[0]
    cpt, cen = CURTO.get(num, (t[1], t[2]))
    fpt, fen, cenario = ILHA[num]
    slugs = [sl for r in t[5] for sl in r if G[sl][12]]
    _vistos.extend(slugs)
    lis = ""
    for sl in slugs:
        g = G[sl]
        apt, aen = ASSUNTO.get(sl, (g[5].split(":")[0], g[6].split(":")[0]))
        recorte = f"img/planeta/{sl}.webp"
        fig = recorte if os.path.exists(os.path.join(RAIZ, recorte)) else icone(sl)
        lis += f'''
          <li><a href="{g[12]}" data-jogo="{sl}"{' class="fino"' if sl in FINO else ""}><img src="{fig}" alt="" loading="lazy" decoding="async"><span class="placa">{T(apt, aen, "b")}<small>{g[1]}</small></span></a></li>'''
    breve = [f for f in PROXIMOS if f[0] == num]
    em = (f'''\n        <p class="ilha-breve">{T("Em breve:", "Coming soon:", "span")} '''
          + ", ".join(f'<a href="/{f[1]}/">{T(G[f[1]][5].split(":")[0], G[f[1]][6].split(":")[0], "span")}</a>' for f in breve) + "</p>") if breve else ""
    figuras = "".join(f'<img src="img/planeta/cenario/{c}.webp" alt="" loading="lazy" decoding="async">' for c in cenario.split())
    return f'''      <section class="ilha" id="ilha-{num}" data-n="{num}" data-q="{len(slugs)}" aria-labelledby="ti-{num}">
        <canvas aria-hidden="true"></canvas>
        <div class="ilha-t"><h3 id="ti-{num}" tabindex="-1"><i aria-hidden="true">{int(num)}</i>{T(cpt, cen, "span")}</h3>{T(fpt, fen)}</div>
        <div class="ilha-c" aria-hidden="true">{figuras}</div>
        <ul>{lis}
        </ul>{em}
      </section>'''

ILHAS = "\n".join(ilha(t) for t in TODAS)
CARTAZES = "\n".join(poster(G[sl]) for sl in _vistos)
assert sorted(_vistos) == sorted(g[0] for g in LIVE + LIVE_STUDIO), "jogo no ar fora das trilhas (ou repetido)"

page = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="__CSP__">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Code Fauna · Different worlds. Different languages. One journey.</title>
<meta name="description" content="Code Fauna: {N_TOTAL} jogos gratuitos, bilíngues e open source para aprender tecnologia, dos fundamentos à IA, da programação à infraestrutura e à eletrônica.">
<meta name="theme-color" content="#0d1611">
<meta property="og:title" content="Code Fauna">
<meta property="og:description" content="Different worlds. Different languages. One journey. {N_TOTAL} jogos gratuitos e open source para aprender tecnologia.">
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
<link rel="stylesheet" href="css/code-fauna.css?v=28">
<link rel="stylesheet" href="css/cara-pixel.css?v=7">
<link rel="stylesheet" href="css/planeta.css?v=3">
<link rel="stylesheet" href="css/ilhas.css?v=8">
<script src="/code-fauna/js/medicao.js" defer></script>
<script src="js/bichos-pixel.js?v=2" defer></script>
<script src="js/cara-pixel.js?v=11" defer></script>
<script src="js/planeta.js?v=4" defer></script>
<script src="js/ilhas.js?v=1" defer></script>
</head>
<body>
<a class="skip" href="#mundos" data-pt="Pular para os jogos" data-en="Skip to the games">Pular para os jogos</a>

<header class="hero">
  <canvas class="px cena-capa" aria-hidden="true"></canvas>
  <div class="veu" aria-hidden="true"></div>
  <div class="raios" aria-hidden="true"></div>
  <div class="ev-pilha" aria-hidden="true"></div>
  <nav class="top" aria-label="Code Fauna">
    <a class="back" href="/">← yucavalcante.com</a>
    <div class="links">
      <a href="#trilhas" data-pt="Planeta" data-en="Planet">Planeta</a>
      <a href="#mundos" data-pt="Jogos" data-en="Games">Jogos</a>
      <a href="#manifesto" data-pt="Manifesto" data-en="Manifesto">Manifesto</a>
      <a href="#aberto" data-pt="Aberto" data-en="Open">Aberto</a>
    </div>
    <div class="ctl">
      <div class="lang" role="group" aria-label="Idioma / Language">
        <button type="button" data-set-lang="pt" aria-pressed="true">PT</button>
        <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </nav>
  <div class="corner tl">Nº 01 — {N_ULTIMO}</div>
  <div class="corner tr" data-pt="Edição 2026 · PT / EN" data-en="2026 edition · PT / EN">Edição 2026 · PT / EN</div>
  <div class="hero-in">
    {MARK}
    <h1><span>Code</span> <em>Fauna</em></h1>
    <p class="claim" lang="en">Different worlds. Different languages. One journey.</p>
    {T(f"{N_TOTAL} jogos grátis para aprender tecnologia, direto no navegador. Sem instalar nada, e a primeira missão de cada jogo não pede conta.", f"{N_TOTAL} free games to learn tech, right in your browser. Nothing to install, and the first mission of each game needs no account.", "p", "sub")}
    <div class="hero-actions"><a class="btn primary" href="#mundos">{T(f"Ver os {N_TOTAL} jogos", f"See the {N_TOTAL} games", "span")}</a><a class="btn" href="#trilhas" data-pt="Girar o planeta" data-en="Spin the planet">Girar o planeta</a></div>
    <div class="cenario">
      <div class="modo" role="group" aria-label="Lugar / Place" data-aria-pt="Lugar" data-aria-en="Place"><button type="button" data-lugar="floresta" aria-pressed="false" data-pt="Floresta" data-en="Forest">Floresta</button><button type="button" data-lugar="oceano" aria-pressed="false" data-pt="Oceano" data-en="Ocean">Oceano</button></div>
      <div class="modo" role="group" aria-label="Estação do ano / Season" data-aria-pt="Estação do ano" data-aria-en="Season"><button type="button" data-estacao="primavera" aria-pressed="false" data-pt="Primavera" data-en="Spring">Primavera</button><button type="button" data-estacao="verao" aria-pressed="false" data-pt="Verão" data-en="Summer">Verão</button><button type="button" data-estacao="outono" aria-pressed="false" data-pt="Outono" data-en="Autumn">Outono</button><button type="button" data-estacao="inverno" aria-pressed="false" data-pt="Inverno" data-en="Winter">Inverno</button></div>
      <p class="agora-sp"><span id="agora-sp" data-pt="No ritmo de São Paulo" data-en="In step with São Paulo">No ritmo de São Paulo</span></p>
    </div>
  </div>
  <nav class="strip" aria-label="Trilhas da coleção">{icons_strip}</nav>
</header>

<main>
  <section id="trilhas" class="tracks-sec" aria-labelledby="t-planeta">
    <div id="planeta" class="planeta">
      <div class="pl-painel">
        <div class="pl-capa"><h2 id="t-planeta" data-pt="Um planeta, dez trilhas" data-en="One planet, ten tracks">Um planeta, dez trilhas</h2>{T("Cada bicho é um jogo. Toque num continente para ver o que dá para aprender ali.", "Each animal is a game. Tap a continent to see what you can learn there.")}</div>
        <ol class="tracks">
{chr(10).join(track(t) for t in TODAS)}
        </ol>
      </div>
    </div>
  </section>

  <section id="mundos" class="mundos" aria-labelledby="t-mundos">
    <div class="mundos-h">
      <h2 id="t-mundos" class="display" data-pt="Os {N_TOTAL} jogos, por assunto." data-en="All {N_TOTAL} games, by subject.">Os {N_TOTAL} jogos, por assunto.</h2>
      {T("Toque num bicho para conhecer o jogo e começar.", "Tap an animal to meet the game and start.")}
    </div>
    <div class="arq">
{ILHAS}
    </div>
  </section>

  <canvas class="px borda-px" data-de="#0b1b2e" data-para="#efe8d8" data-tipo="po" aria-hidden="true"></canvas>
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
  <canvas class="px borda-px" data-de="#efe8d8" data-para="#0d1611" data-tipo="grama" aria-hidden="true"></canvas>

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

<!-- o cartaz de cada jogo: js/ilhas.js abre o do bicho tocado na janela; sem JavaScript, o bicho leva direto ao jogo -->
<div id="cartazes" hidden>
{CARTAZES}
</div>
<dialog id="janela" aria-label="Jogo"><button type="button" class="fecha" data-pt="Fechar" data-en="Close">Fechar</button><div class="cabe"></div></dialog>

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
if CONFERIR:
    if open(OUT, encoding="utf-8").read() != page:
        sys.exit(f"{OUT} está desatualizado: rode python3 ferramentas/gerar_pagina.py")
    print(f"{OUT} em dia.")
else:
    open(OUT, "w", encoding="utf-8").write(page)
