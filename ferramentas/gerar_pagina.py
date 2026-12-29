#!/usr/bin/env python3
"""Gera a página /code-fauna/ (index.html) do hub Code Fauna.
Uso:
  python3 ferramentas/gerar_pagina.py              # grava o index.html
  python3 ferramentas/gerar_pagina.py saida.html   # grava em outro arquivo
  python3 ferramentas/gerar_pagina.py --conferir   # só confere se o index.html está em dia, sem gravar"""
import html, sys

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
    ("otter-ops", "Otter.ops", "#163a5c", "#f5c842", "#eef4fa", "Gestão de projetos e operações", "Project and operations management",
     "Plan. Improve. Deliver.", "lontra", "otter", "Diorama de papel sobre carta náutica", "Paper diorama on a nautical chart", "/otter-ops/",
     "No porto de Luma, a lontra Otter pergunta “o que acontece se isso atrasar?”, mas o plano é seu. Com o Davi e a Mestra Iara, você reforma o Cais 3 e depois melhora o balcão de cargas e passageiros: escopo, EAP, caminho crítico, recursos, riscos, Scrum, Kanban, processos, Lean, qualidade, gargalos e indicadores. São 12 mundos, 36 missões com dez aparelhos de gestão simulados e um projeto final, do zero.",
     "In the port of Luma, Otter the otter asks “what happens if this slips?”, but the plan is yours. With Davi and Captain Iara, you renovate Pier 3 and then improve the cargo and passenger counter: scope, WBS, critical path, resources, risk, Scrum, Kanban, processes, Lean, quality, bottlenecks and indicators. 12 worlds, 36 missions with ten simulated management tools and a final project, from zero."),
    # nº 41 no portfólio oficial (decisão 0038); jogável com os 10 mundos desde 29/12/2026
    ("bear-price", "Bear.price", "#7d2230", "#f2bd4b", "#fff6e6", "Precificação", "Pricing",
     "Know the cost. Set the price. Bake again.", "urso-de-óculos", "spectacled bear", "Biscoito decorado com glacê", "Iced cookie", "/bear-price/",
     "A padaria vive cheia e no fim do mês falta dinheiro. Com o Gabriel, um urso-de-óculos padeiro, você descobre quanto cada produto custa e quanto cobrar: ficha técnica, contas do mês, perdas, margem, taxas, promoções e reajuste. São 10 mundos, 30 missões com bancada de contas e um projeto final, do zero. No Porão, o nível avançado, são mais 14 missões: elasticidade, teste de preço, pacotes, atacado e custo de oportunidade.",
     "The bakery is always full and the money is gone by the end of the month. With Gabriel, a spectacled bear and baker, you find out what each product costs and what to charge: recipe costing, monthly bills, waste, margin, fees, promotions and price rises. 10 worlds, 30 missions with a costing bench and a final project, from zero. The advanced level, in the Cellar, adds 14 missions: elasticity, price tests, bundles, wholesale and opportunity cost."),
    # nº 30 no portfólio oficial (decisões 0012 e 0048); jogável com os 12 mundos desde 29/12/2026
    ("honeybee-auto", "Honeybee.auto", "#2a2622", "#f2b233", "#f7efdf", "Automação de processos", "Process automation",
     "Work smarter, together.", "abelha-europeia", "western honey bee", "Encáustica gráfica", "Graphic encaustic", "/honeybee-auto/",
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

# Próxima leva (decisões 0041 e 0043): só a ementa publicada em yucavalcante.com/<slug>/, sem número e fora da contagem da coleção.
# Aparecem no fim da trilha indicada, com "em breve" e link para a ementa; não têm pôster.
# trilha, slug, nome, cor de fundo, cor de destaque, cor do texto, área pt/en, slogan, mascote pt/en
PROXIMOS = [
    ("02", "rhino-class", "Rhino.class", "#1f2f5a", "#e0a93f", "#f5ecd7", "Java e orientação a objetos", "Java and object-oriented programming",
     "Stamp it. Dye it. Ship it.", "rinoceronte-de-java", "Javan rhinoceros"),
    ("04", "pangolin-db", "Pangolin.db", "#1f4a44", "#e0a074", "#faf8f2", "Bancos NoSQL", "NoSQL databases",
     "Shape it. Spread it. Trust it.", "pangolim", "pangolin"),
    ("04", "groundhog-cast", "Groundhog.cast", "#23395d", "#f2c14b", "#fcfaf3", "Séries temporais: Holt-Winters, ARIMA e Prophet", "Time series: Holt-Winters, ARIMA and Prophet",
     "Look back. Look ahead. Own the error.", "marmota", "groundhog"),
    ("05", "lyrebird-nlp", "Lyrebird.nlp", "#3a2415", "#d9a05a", "#f5ecd9", "NLP e text mining: TF-IDF, sentimento, Word2Vec e BERT", "NLP and text mining: TF-IDF, sentiment, Word2Vec and BERT",
     "Hear it. Count it. Mean it.", "ave-lira", "lyrebird"),
    ("05", "magpie-rec", "Magpie.rec", "#2b2226", "#f2b62c", "#fffaf0", "Recomendação: Apriori, filtragem colaborativa, SVD e ALS", "Recommendation: Apriori, collaborative filtering, SVD and ALS",
     "Listen. Suggest. Leave room.", "pega", "magpie"),
    ("05", "rat-rl", "Rat.rl", "#4a0f1d", "#f7c43a", "#fbeed0", "Aprendizado por reforço: Q-learning, SARSA, DQN e PPO", "Reinforcement learning: Q-learning, SARSA, DQN and PPO",
     "Try. Fail. Try better.", "rato", "rat"),
    ("05", "dragonfly-cv", "Dragonfly.cv", "#1c5a6b", "#f0bd3c", "#f6ead0", "Visão computacional e robótica: OpenCV, YOLO, PID e SLAM", "Computer vision and robotics: OpenCV, YOLO, PID and SLAM",
     "See it. Judge it. Steer it.", "libélula", "dragonfly"),
    ("09", "bat-a11y", "Bat.a11y", "#22324f", "#e3a084", "#fdfaf2", "Acessibilidade digital", "Digital accessibility",
     "Listen. Feel. Open the way.", "morcega frugívora", "fruit-eating bat"),
    ("09", "parrot-copy", "Parrot.copy", "#173f6b", "#fbcf3f", "#fffaf0", "Textos de tela (UX writing)", "Interface text (UX writing)",
     "Say it. Cut it. Test it.", "papagaio-verdadeiro", "turquoise-fronted amazon"),
]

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
             "bear-price", "collie-dev", "eel-grid", "starling-vec", "sloth-invest", "hedgehog-risk", "platypus-bio", "cat-q"]
# Números já combinados para jogos que chegam em paralelo: valem mesmo que um número anterior ainda não esteja na página (decisão 0044)
NUM_FIXO = {"sloth-invest": 46, "hedgehog-risk": 48, "platypus-bio": 47, "cat-q": 45}
NUM = {sl: NUM_FIXO.get(sl, k + 1) for k, sl in enumerate(PORTFOLIO)}
STUDIO_ALL = [sl for sl in PORTFOLIO if sl in {g[0] for g in STUDIO} | FUTUROS_STUDIO]
# As contagens dos textos da página saem daqui: jogo novo não pede mais trocar número à mão.
N_TOTAL, N_CORE, N_STUDIO, N_ULTIMO = len(PORTFOLIO), len(PORTFOLIO) - len(STUDIO_ALL), len(STUDIO_ALL), max(NUM.values())
STUDIO_FUT = {sl for sl in STUDIO_ALL if sl not in {g[0] for g in STUDIO}}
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
               "bowerbird-viz": (340, 230), "centipede-chain": (340, 230), "termite-cicd": (340, 240), "bear-price": (340, 250), "collie-dev": (340, 250), "eel-grid": (340, 240), "starling-vec": (340, 240), "sloth-invest": (340, 250), "platypus-bio": (340, 240), "cat-q": (340, 250), "hedgehog-risk": (340, 240)}.items():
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
        if sl in PROX:
            st = T("Em breve · clique para ver a ementa", "Coming soon · click to see the syllabus", "span", "tip-st")
        num = T("Em breve", "Coming soon", "small") if sl in PROX else f"<small>Nº {NUM[sl]:02d}</small>"
        href = g[12] if live else f"/{sl}/" if sl in PROX else "#" + sl
        cls = " live" if live else (" ementa" if sl in EMENTA else " por-vir")
        tip_id = f"tip-{tid}-{k}-{j}"
        items.append(f'''<a class="stop{cls}" href="{href}" style="--c:{g[3]};--bg:{g[2]};--jf:{selo_jogar(g[3], g[2])[0]};--jt:{selo_jogar(g[3], g[2])[1]};--d:{(k * 2 + j) * -1.7:.1f}s" aria-describedby="{tip_id}">
            <span class="bob"><span class="ring"><img src="{icone(sl)}" alt="" width="44" height="44"></span></span>
            <span class="name">{g[1]}</span>{T("jogar", "play", "span", "jogar") if live else T("em breve", "coming soon", "span", "jogar em-breve")}
            <span class="tip" role="tooltip" id="{tip_id}"><span class="tip-h"><img src="{icone(sl)}" alt="" width="34" height="34"><span><b>{num} {g[1]}</b><em lang="en">{g[7]}</em></span></span>{T(g[5], g[6], "span", "tip-area")}{st}</span>
          </a>''')
    if len(slugs) > 1:
        lab = T("Comece por um", "Start with either", "span", "door-label") if conj[0] == "ou" else T("Comece pelos dois", "Start with both", "span", "door-label")
        return f'<li style="--i:{k}"><div class="pair door">{lab}{"".join(items)}</div></li>'
    return f'<li style="--i:{k}"><div class="pair">{"".join(items)}</div></li>'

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
     "Perguntar, guardar, mover, mapear, governar, procurar por sentido e ler o DNA: dados para decidir com confiança.",
     "Ask, store, move, map, govern, search by meaning and read DNA: data to decide with confidence.",
     [["sepia-lab"], ["mole-sql"], ["beaver-flow"], ["turtle-geo"], ["elephant-gov"], ["starling-vec"], ["platypus-bio"]], [], "", ""),
    ("05", "Inteligência artificial", "Artificial intelligence",
     "Do modelo clássico às redes neurais, à produção e a aplicações de IA que dá para confiar.",
     "From classic models to neural networks, production and AI applications you can trust.",
     [["raccoon-ml"], ["axolotl-dl"], ["orca-ml"], ["meerkat-bot"]], [], "", ""),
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
     "Da tela ao lançamento: desenhar para pessoas, decidir o que construir e levar o projeto até o fim.",
     "From screen to launch: design for people, decide what to build and see the project through.",
     [["morpho-ux"], ["chameleon-product"], ["otter-ops"]], [], "", ""),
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
    "04": ("Formular perguntas e ler dados com senso crítico, consultar bancos com SQL, montar pipelines confiáveis, analisar mapas com Python, governar a qualidade e a privacidade dos dados, abrir por dentro a busca em bancos vetoriais e analisar sequências de DNA.",
           "Asking questions and reading data critically, querying databases with SQL, building reliable pipelines, analysing maps with Python, governing data quality and privacy, opening up how vector database search works and analysing DNA sequences.",
           "A transformar dados brutos em decisões que dá para defender.",
           "Turning raw data into decisions you can stand behind."),
    "05": ("Machine learning clássico e validação, redes neurais e transformers, levar modelos e LLMs à produção e construir assistentes com busca em documentos, ferramentas e agentes.",
           "Classic machine learning and validation, neural networks and transformers, taking models and LLMs to production and building assistants with document search, tools and agents.",
           "A criar IA que funciona fora do laboratório, medindo quando ela acerta e quando não dá para confiar.",
           "Building AI that works outside the lab, measuring when it is right and when it can't be trusted."),
    "06": ("Terminal Linux e Git, como as redes levam cada mensagem, defesa contra ataques e resposta a incidentes, nuvem e sistemas distribuídos, circuitos, sensores e IoT com Arduino e ESP32, e energia elétrica, da conta de luz à microrrede.",
           "The Linux terminal and Git, how networks carry every message, defending against attacks and responding to incidents, cloud and distributed systems, circuits, sensors and IoT with Arduino and ESP32, and electricity, from the power bill to the microgrid.",
           "A manter serviços no ar, seguros e resilientes, da nuvem à rede elétrica que mantém tudo ligado.",
           "Keeping services up, secure and resilient, from the cloud to the power grid that keeps everything on."),
}
# números por extenso para as contagens calculadas a partir dos dados (até os 30 jogos das trilhas)
NUM_PT = {k + 1: v for k, v in enumerate(['Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze', 'Catorze', 'Quinze', 'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte', 'Vinte e um', 'Vinte e dois', 'Vinte e três', 'Vinte e quatro', 'Vinte e cinco', 'Vinte e seis', 'Vinte e sete', 'Vinte e oito', 'Vinte e nove', 'Trinta'])}
NUM_EN = {k + 1: v for k, v in enumerate(['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty', 'Twenty-one', 'Twenty-two', 'Twenty-three', 'Twenty-four', 'Twenty-five', 'Twenty-six', 'Twenty-seven', 'Twenty-eight', 'Twenty-nine', 'Thirty'])}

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
import random as _r
LIVRO = [("c", "2.500"), ("d", "1.200"), ("c", "2.230"), ("d", "980"), ("d", "1.300")]
def _livro():
    rr = _r.Random(5)
    pauta = "".join(f'<path d="M560 {y} H1040"/>' for y in range(230, 348, 13))
    cols = '<path d="M880 212 V350 M960 212 V350"/><path d="M560 212 H1040" stroke-width="2"/>'
    lanc = []
    for k, (tp, val) in enumerate(LIVRO):
        y = 241 + k * 13
        x_ = 610 + rr.randint(0, 10)
        for _ in range(rr.randint(2, 3)):
            ln = rr.randint(26, 70); lanc.append(f'<path d="M{x_} {y - 4} h{ln}" class="desc"/>'); x_ += ln + rr.randint(6, 10)
        xv = 950 if tp == "d" else 1030
        lanc.append(f'<text x="{xv}" y="{y}" text-anchor="end" class="{"deb" if tp == "d" else "cred"}">{val}</text>')
    return pauta, cols, "".join(lanc)
_pauta, _cols, _lanc = _livro()
def _moedas(x, y, n, rx=15, ry=5):
    """Pilha de moedas douradas: borda escura, face clara no topo e um brilho."""
    p_ = "".join(f'<path d="M{x - rx} {y - k * ry:.1f} v{-ry * .8:.1f} a{rx} {ry} 0 0 0 {2 * rx} 0 v{ry * .8:.1f} a{rx} {ry} 0 0 1 {-2 * rx} 0Z" fill="#c98f22" stroke="#7a5310" stroke-width=".8"/>' for k in range(n))
    t = y - (n - 1) * ry - ry * .8
    return (p_ + f'<ellipse cx="{x}" cy="{t:.1f}" rx="{rx}" ry="{ry}" fill="#f3c94e" stroke="#7a5310" stroke-width=".8"/>'
            f'<ellipse cx="{x}" cy="{t:.1f}" rx="{rx * .62:.1f}" ry="{ry * .6:.1f}" fill="none" stroke="#b07a1a" stroke-width=".8"/>'
            f'<path d="M{x - rx * .5:.1f} {t - ry * .35:.1f} q{rx * .3:.1f} -{ry * .3:.1f} {rx * .6:.1f} -{ry * .2:.1f}" stroke="#fff3c0" stroke-width="1.2" fill="none" stroke-linecap="round"/>')
SCENES["grafico"] = f"""<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><radialGradient id="gf-luz" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd99a" stop-opacity=".5"/><stop offset=".5" stop-color="#ffc878" stop-opacity=".16"/><stop offset="1" stop-color="#ffd99a" stop-opacity="0"/></radialGradient>
  <linearGradient id="gf-mesa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a30"/><stop offset="1" stop-color="#2e2016"/></linearGradient>
  <linearGradient id="gf-cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd99a" stop-opacity="0"/><stop offset="1" stop-color="#ffd99a" stop-opacity=".22"/></linearGradient>
  <linearGradient id="gf-fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff"/></linearGradient><mask id="gf-mask"><rect x="440" width="760" height="300" fill="url(#gf-fade)"/></mask></defs>
  <g class="perto">
    <g mask="url(#gf-mask)"><path d="M470 300 L540 214 H1200 V300Z" fill="url(#gf-mesa)"/><path d="M540 214 H1200" stroke="#8a6440" stroke-width="2"/></g>
    <path d="M640 120 L520 300 H1100 L940 120Z" fill="url(#gf-cone)" opacity=".6"/>
    <ellipse cx="790" cy="256" rx="280" ry="70" fill="url(#gf-luz)"/>
    <g transform="translate(790 236) scale(.62) translate(-800 -276) rotate(-1.2 800 276)">
      <rect x="566" y="214" width="474" height="140" rx="4" fill="#0b0a08" opacity=".45" transform="translate(7 7)"/>
      <rect x="572" y="210" width="466" height="142" rx="4" fill="#d9ccb0" transform="rotate(2 800 280)"/>
      <rect x="560" y="200" width="480" height="152" rx="4" fill="#e9dfc4"/>
      <g fill="none" stroke="#9cb4d6" stroke-width="1">{_pauta}</g>
      <path d="M598 200 V352" stroke="#d6483a" stroke-width="1.6"/>
      <g fill="none" stroke="#9cb4d6" stroke-width="1.2">{_cols}</g>
      <g font-family="Inter, system-ui, sans-serif" font-size="9" font-weight="600" letter-spacing="1.2" fill="#3a4a66"><text x="608" y="224">HISTÓRICO</text><text x="890" y="224">DÉBITO</text><text x="970" y="224">CRÉDITO</text><text x="870" y="320" text-anchor="end">TOTAL</text><text x="870" y="340" text-anchor="end">SALDO</text></g>
      <g class="lancamentos" fill="none" stroke-width="2.4" stroke-linecap="round" font-family="Inter, system-ui, sans-serif" font-size="10" font-weight="600">{_lanc}</g>
      <path d="M888 308 h66 M968 308 h66" stroke="#3a4a66" stroke-width="1"/>
      <g font-family="Inter, system-ui, sans-serif" font-size="11" font-weight="700"><text x="950" y="320" text-anchor="end" fill="#c23a2c">3.480</text><text x="1030" y="320" text-anchor="end" fill="#1f8a52">4.730</text></g>
      <path d="M888 324 h66 M968 324 h66" stroke="#3a4a66" stroke-width="1.4"/><path d="M888 327 h66 M968 327 h66" stroke="#3a4a66" stroke-width="1"/>
      <g class="saldo"><ellipse cx="1004" cy="337" rx="30" ry="9.5" fill="none" stroke="#d6483a" stroke-width="2" transform="rotate(-4 1004 337)"/><text x="1004" y="341" text-anchor="middle" font-family="Inter, system-ui, sans-serif" font-size="12" font-weight="700" fill="#1f8a52">1.250</text></g>
    </g>
    <g class="moedas-pilha"><ellipse cx="578" cy="291" rx="44" ry="6" fill="#120c08" opacity=".45"/>{_moedas(564, 288, 6, 14, 4.6)}{_moedas(596, 290, 3, 12, 4)}</g>
  </g>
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

# Cenários das trilhas Studio (decisão 0034)
def _predios(n, x0, x1, hmin, hmax, cor, janelas, seed):
    rr = _r.Random(seed); x = x0; out = []; jan = []
    while x < x1:
        w = rr.choice([34, 42, 50, 58]); h = rr.uniform(hmin, hmax); y = 300 - h
        out.append(f'<rect x="{x}" y="{y:.0f}" width="{w}" height="{h:.0f}"/>')
        if rr.random() < .3: out.append(f'<rect x="{x + w / 2 - 2:.0f}" y="{y - 14:.0f}" width="4" height="14"/>')
        if janelas:
            for jy in range(int(y) + 10, 286, 16):
                for jx in range(x + 7, x + w - 9, 12):
                    if rr.random() < .2:
                        tela = rr.random() < .7
                        jan.append(f'<rect class="{"tela" if tela else "luz"}" x="{jx}" y="{jy}" width="6" height="7" style="--wd:{-rr.uniform(0, 9):.1f}s;--wt:{rr.uniform(5, 11):.1f}s"/>')
        if janelas and w >= 42 and h > 50 and rr.random() < .55:
            mx, my = x + 8, int(y) + 12
            jan.append(f'<g class="monitor"><rect x="{mx - 1}" y="{my - 1}" width="22" height="16" rx="2" fill="#e8f6ff"/><rect x="{mx + 1}" y="{my + 3}" width="18" height="10" fill="#4fb3f0"/><path d="M{mx + 3} {my + 6} h7 M{mx + 3} {my + 9} h11" stroke="#e8f6ff" stroke-width="1.3"/><circle cx="{mx + 17}" cy="{my + 1}" r=".9" fill="#ff8a6a"/></g>')
        x += w + rr.choice([0, 2, 4])
    return "".join(out), "".join(jan)
_far, _ = _predios(0, 540, 1200, 50, 120, "", False, 3)
_near, _jan = _predios(0, 560, 1200, 30, 92, "", True, 11)
_cel_p, _cel_j = _predios(0, 520, 690, 14, 34, "", True, 21)
def _antena(x, y, k):
    return (f'<path d="M{x} {y} v-26" stroke="#2f2444" stroke-width="2.4"/><path d="M{x - 6} {y - 12} h12 M{x - 4} {y - 19} h8" stroke="#2f2444" stroke-width="1.6"/><circle class="pisca" cx="{x}" cy="{y - 27}" r="3" fill="#ff8a6a" style="--pd:{-k * .9:.1f}s"/>'
            f'<g class="wifi" fill="none" stroke="#9fd8ff" stroke-width="2.2" stroke-linecap="round" style="--pd:{-k * .9:.1f}s"><path d="M{x - 6} {y - 33} q6 -6 12 0"/><path d="M{x - 11} {y - 38} q11 -10 22 0"/></g>')
def _mastro(x, y, k):
    return f'<path d="M{x} {y} v-24" stroke="#2f2444" stroke-width="2.4"/><circle class="pisca" cx="{x}" cy="{y - 25}" r="3" fill="#ff8a6a" style="--pd:{-k * .9:.1f}s"/>'
def _cabo(x1, y1, x2, y2, k):
    mx, my = (x1 + x2) / 2, max(y1, y2) + 26
    d = f"M{x1} {y1} Q{mx} {my} {x2} {y2}"
    return (f'<path d="{d}" fill="none" stroke="#2f2444" stroke-width="1.6"/>'
            + "".join(f'<circle class="pacote" r="2.4" fill="#d6f2ff" style="offset-path:path(\'{d}\');--pd:{-k * 1.3 - j * 1.07:.2f}s"/>' for j in range(3)))
SCENES["cidade"] = f"""<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs>
    <linearGradient id="cd-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb08a" stop-opacity="0"/><stop offset=".4" stop-color="#ffa982" stop-opacity=".4"/><stop offset=".7" stop-color="#f5b08e" stop-opacity=".6"/><stop offset="1" stop-color="#ffd2a6" stop-opacity=".75"/></linearGradient>
    <radialGradient id="cd-sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0c8" stop-opacity="1"/><stop offset=".35" stop-color="#ffc48a" stop-opacity=".55"/><stop offset="1" stop-color="#ffb08a" stop-opacity="0"/></radialGradient>
    <linearGradient id="cd-fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff" stop-opacity="1"/></linearGradient>
    <mask id="cd-mask"><rect x="520" width="680" height="300" fill="url(#cd-fade)"/></mask>
    <mask id="cd-mask-ceu"><rect x="480" width="720" height="300" fill="url(#cd-fade)"/></mask>
  </defs>
  <rect y="0" width="1200" height="300" fill="url(#cd-ceu)" mask="url(#cd-mask-ceu)"/>
  <g class="perto">
    <circle class="sun-glow cd-glow" cx="900" cy="196" r="230" fill="url(#cd-sol)"/>
    <circle cx="900" cy="196" r="30" fill="#fff4d6"/>
    
    <g mask="url(#cd-mask)"><g fill="#7a5a86">{_far}</g><g fill="#33284a">{_near}</g><g class="janelas">{_jan}</g></g>
    {_cabo(780, 205, 990, 209, 0)}<g mask="url(#cd-mask)"><rect x="520" y="286" width="680" height="4" fill="#6a5680"/><rect x="520" y="290" width="680" height="10" fill="#1e1630"/><path d="M520 295 H1200" stroke="#ffd89a" stroke-opacity=".55" stroke-width="1.4" stroke-dasharray="14 12"/></g>{_antena(780, 232, 0)}{_antena(990, 236, 1)}
  </g>
</svg>"""
def _arvore(x, y, h, ang, prof, rr, out):
    import math
    x2 = x + h * math.cos(ang); y2 = y - h * math.sin(ang)
    out.append(f'<path d="M{x:.1f} {y:.1f} L{x2:.1f} {y2:.1f}" stroke-width="{max(1, prof * 1.6):.1f}"/>')
    if prof > 0:
        for d in (-.42, .38) if prof > 2 else (-.5, .05, .5):
            _arvore(x2, y2, h * rr.uniform(.62, .78), ang + d + rr.uniform(-.12, .12), prof - 1, rr, out)
def _arv(x, y, h, seed, copa=True):
    rr = _r.Random(seed); out = []
    _arvore(x, y, h * .42, 1.57 + rr.uniform(-.05, .05), 5, rr, out)
    tr = "".join(out)
    if not copa: return tr, ""
    import re as _re
    pts = [(float(a_), float(b_)) for a_, b_ in _re.findall(r'L([\d.]+) ([\d.]+)"', tr)]
    pts = [p_ for p_ in pts if p_[1] < y - h * .45]
    fol = "".join(f'<ellipse cx="{px + rr.uniform(-9, 9):.0f}" cy="{py + rr.uniform(-7, 7):.0f}" rx="{rr.uniform(3.5, 6):.1f}" ry="{rr.uniform(2, 3.4):.1f}" transform="rotate({rr.uniform(-50, 50):.0f} {px:.0f} {py:.0f})" fill="{rr.choice(["#e0782e", "#c9531f", "#e9a23b", "#f2c14e", "#d8662a"])}"/>' for px, py in pts for _ in range(3))
    return tr, fol
def _par(x, y, h, seed, cor):
    tr, fol = _arv(x, y, h, seed)
    return f'<g stroke="{cor}" stroke-linecap="round" fill="none">{tr}</g><g class="copa" style="--cd:{-seed * .8:.1f}s">{fol}</g>'
def _folha(x, y, L, ang, cor):
    """Folha de outono: lâmina pontuda, pecíolo e nervura central escura."""
    import math
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def P(u, v): return f"{x + u * c - v * s_:.1f} {y + u * s_ + v * c:.1f}"
    w = L * .3
    return (f'<path d="M{P(-L / 2, 0)} Q{P(-L * .1, -w)} {P(L / 2, 0)} Q{P(-L * .1, w)} {P(-L / 2, 0)}Z" fill="{cor}"/>'
            f'<path d="M{P(-L / 2 - L * .18, 0)} L{P(L * .42, 0)}" stroke="#6a2a10" stroke-opacity=".7" stroke-width="{max(.8, L * .07):.1f}"/>')
def _barras(x0, y, alturas, seed, lw=22, gap=10, eixo=True):
    """Histograma de folhas: folhas soltas e inclinadas empilhadas em colunas, com eixos e marcas como um gráfico."""
    rr = _r.Random(seed); out = []
    cores = ["#e0782e", "#c9531f", "#e9a23b", "#b8441a", "#f2c14e", "#9a3a14"]
    L = lw * .62; passo = L * .42
    for k, hh in enumerate(alturas):
        cx = x0 + k * (lw + gap)
        for j in range(max(1, int(hh / passo))):
            for i in (0, 1, 2):
                lx = cx + lw * (.24 + .26 * i) + rr.uniform(-1, 1); ly = y - L * .3 - j * passo + rr.uniform(-1, 1)
                out.append(_folha(lx, ly, L * rr.uniform(.75, 1.05), rr.uniform(-18, 18) + rr.choice((0, 180)), rr.choice(cores)))
        topo = y - L * .3 - (max(1, int(hh / passo)) - 1) * passo - L * .22
        out.append(_folha(cx + lw * .5 + rr.uniform(-2, 2), topo - 1, L * .9, rr.uniform(-10, 10), rr.choice(cores)))
    fim = x0 + len(alturas) * (lw + gap) - gap + 2
    if eixo:
        top = y - max(alturas) - 2
        ticks = "".join(f'<path d="M{x0 - 10} {y - t} h-4"/>' for t in sorted(set(alturas)))
        ax = ""
    else:
        ax = ""
    if eixo:
        ax += f'<g stroke="#f6d39a" stroke-opacity=".75" stroke-width="1.6" stroke-linecap="round" fill="none"><path d="M{x0 - 10} {top} V{y} H{fim}"/>{ticks}</g>'
    return ax + "".join(out)
SCENES["outono"] = f"""<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><radialGradient id="ou-sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd59a" stop-opacity=".8"/><stop offset="1" stop-color="#f3a35b" stop-opacity="0"/></radialGradient></defs>
  <circle class="sun-glow ou-glow" cx="728" cy="214" r="170" fill="url(#ou-sol)"/>
  <circle class="perto" cx="728" cy="214" r="17" fill="#ffe2b0" opacity=".95"/>
  <path class="perto" d="M0 300 L0 236 C200 222 420 244 640 230 S1000 214 1200 228 L1200 300Z" fill="#8a5224"/>
  <g class="perto">{_par(640, 268, 78, 2, "#3a1e0c")}{_par(960, 266, 66, 4, "#3a1e0c")}{_par(560, 268, 50, 7, "#3a1e0c")}</g>
  <path class="perto" d="M0 300 L0 262 C240 254 460 270 720 260 S1020 252 1200 260 L1200 300Z" fill="#5a3016"/>
  <path d="M0 300 L0 284 C260 280 520 290 780 284 S1060 280 1200 286 L1200 300Z" fill="#3a1e0c"/>
  <g class="perto"><g class="barras-folhas">{_barras(780, 290, (22, 46, 76, 60, 34), 9)}</g></g>
</svg>"""
def _folha_bananeira(x, y, comp, ang, cor, nerv):
    """Folha longa de bananeira, com nervura central e rasgos laterais."""
    import math
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def pt(u, v): return f"{x + u * c - v * s_:.1f} {y - (u * s_ + v * c):.1f}"
    w = comp * .2
    d = f"M{pt(0, 0)} C{pt(comp * .3, w)} {pt(comp * .75, w * 1.05)} {pt(comp, 0)} C{pt(comp * .75, -w * 1.05)} {pt(comp * .3, -w)} {pt(0, 0)}Z"
    rasgos = "".join(f'<path d="M{pt(comp * t, 0)} L{pt(comp * (t + .07), w * k * .95)}"/>' for t, k in ((.3, 1), (.48, -1), (.62, 1), (.74, -1)))
    return f'<path d="{d}" fill="{cor}"/><g stroke="{nerv}" stroke-width="2" fill="none" stroke-linecap="round"><path d="M{pt(0, 0)} L{pt(comp * .96, 0)}"/>{rasgos}</g>'
def _estufa(x0, x1, y, h, sw=2.4, baias=2):
    """Estufa de vidro: baias em arco alto, montantes verticais, vidro com reflexo e gotas de condensação."""
    w = (x1 - x0) / baias; rr = _r.Random(int(x0)); ombro = y - h * .55
    vidro = "".join(f'<path d="M{x0 + k * w:.0f} {ombro:.0f} Q{x0 + k * w + w / 2:.0f} {y - h * 1.18:.0f} {x0 + (k + 1) * w:.0f} {ombro:.0f} V{y} H{x0 + k * w:.0f}Z"/>' for k in range(baias))
    arcos = "".join(f'<path d="M{x0 + k * w:.0f} {y} V{ombro:.0f} Q{x0 + k * w + w / 2:.0f} {y - h * 1.18:.0f} {x0 + (k + 1) * w:.0f} {ombro:.0f} V{y}"/>' for k in range(baias))
    mont = "".join(f'<path d="M{x0 + k * w + w * f:.0f} {y} V{ombro - (h * .4) * (1 - (2 * f - 1) ** 2):.0f}"/>' for k in range(baias) for f in (.25, .5, .75))
    trav = f'<path d="M{x0} {y - h * .28:.0f} H{x1}"/>'
    refl = ""
    gotas = "".join(f'<circle cx="{rr.uniform(x0 + 6, x1 - 6):.0f}" cy="{rr.uniform(ombro, y - 8):.0f}" r="{rr.uniform(.8, 1.6):.1f}"/>' for _ in range(int((x1 - x0) / 10)))
    return (f'<g class="estufa"><g fill="#d8fff0" fill-opacity=".14">{vidro}</g>'
            f'<g fill="none" stroke="#ffffff" stroke-opacity=".09" stroke-linecap="round">{refl}</g>'
            f'<g fill="#e8fff6" fill-opacity=".35">{gotas}</g>'
            f'<g fill="none" stroke="#d8f5e4" stroke-opacity=".55" stroke-width="{sw}" stroke-linejoin="round">{arcos}{trav}</g>'
            f'<g fill="none" stroke="#d8f5e4" stroke-opacity=".3" stroke-width="{sw * .6:.1f}">{mont}</g></g>')
def _monstera(x, y, comp, ang, cor, fundo, haste="#2f7a50", seed=1, haste_f=.55, jovem=False):
    """Folha de costela-de-adão: coração com dois lobos na base, fendas fundas do contorno até perto da nervura, e furos."""
    import math
    rr = _r.Random(seed)
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    hx, hy = x, y
    bx, by = x + comp * haste_f * c, y - comp * haste_f * s_
    def pt(u, v): return (bx + u * c - v * s_, by - (u * s_ + v * c))
    P = lambda u, v: "%.1f %.1f" % pt(u, v)
    L = comp; W = comp * .52
    contorno = (f"M{P(0, 0)} C{P(-L * .18, W * .5)} {P(L * .05, W * 1.05)} {P(L * .45, W * .98)} "
                f"C{P(L * .8, W * .9)} {P(L * 1.02, W * .35)} {P(L, 0)} "
                f"C{P(L * 1.02, -W * .35)} {P(L * .8, -W * .9)} {P(L * .45, -W * .98)} "
                f"C{P(L * .05, -W * 1.05)} {P(-L * .18, -W * .5)} {P(0, 0)}Z")
    fendas = []
    for t in (() if jovem else (.22, .42, .62, .8)):
        for k in (1, -1):
            ew = W * (1 - ((t - .45) / .62) ** 2) * .98
            fendas.append(f'<path d="M{P(L * t, ew * k * 1.08)} L{P(L * (t + .02), ew * k * .32)} L{P(L * (t + .08), ew * k * 1.08)}Z"/>')
    furos = "".join(f'<ellipse cx="{pt(L * t, W * .2 * k)[0]:.1f}" cy="{pt(L * t, W * .2 * k)[1]:.1f}" rx="{L * .045:.1f}" ry="{L * .028:.1f}" transform="rotate({-ang:.0f} {pt(L * t, W * .2 * k)[0]:.1f} {pt(L * t, W * .2 * k)[1]:.1f})"/>' for t, k in (() if jovem else ((.3, 1), (.62, -1))))
    return (f'<path d="M{hx:.1f} {hy:.1f} Q{(hx + bx) / 2 + 6:.1f} {(hy + by) / 2:.1f} {bx:.1f} {by:.1f}" stroke="{haste}" stroke-width="2.6" fill="none"/>'
            f'<path d="{contorno}" fill="{cor}"/><g fill="{fundo}">{"".join(fendas)}{furos}</g>'
            f'<path d="M{P(0, 0)} Q{P(L * .5, W * .06)} {P(L * .95, 0)}" stroke="#1f6a44" stroke-width="1.4" fill="none"/>')
def _heliconia(x, y, alt, seed=1):
    """Helicônia (bico-de-papagaio): haste e brácteas vermelhas com ponta amarela, em zigue-zague."""
    rr = _r.Random(seed); out = [f'<path d="M{x} {y} Q{x + 4} {y - alt * .6:.0f} {x + 2} {y - alt}" stroke="#2f7a50" stroke-width="2.4" fill="none"/>']
    for k in range(5):
        yy = y - alt * .45 - k * alt * .12; lado = 1 if k % 2 else -1; xx = x + 2 + lado * 2
        out.append(f'<path d="M{xx} {yy:.0f} q{lado * 14} -2 {lado * 18} -12 q{-lado * 8} 6 {-lado * 18} 4Z" fill="#e8453c"/><path d="M{xx + lado * 15} {yy - 9:.0f} l{lado * 3} -3" stroke="#ffd25a" stroke-width="2.4" stroke-linecap="round"/>')
    return "".join(out)
def _hibisco(x, y, r, cor="#e8453c"):
    """Flor de hibisco: cinco pétalas largas e o estame amarelo saindo do centro."""
    pet = "".join(f'<ellipse cx="{x}" cy="{y - r * .55:.1f}" rx="{r * .48:.1f}" ry="{r * .62:.1f}" transform="rotate({k * 72} {x} {y})"/>' for k in range(5))
    return f'<g fill="{cor}">{pet}</g><circle cx="{x}" cy="{y}" r="{r * .22:.1f}" fill="#7a1a1a"/><path d="M{x} {y} l{r * .5:.1f} {-r * .7:.1f}" stroke="#ffd25a" stroke-width="{max(1, r * .12):.1f}" stroke-linecap="round"/>'
def _etiqueta(x, y, txt, esc=1):
    """Plaquinha de canteiro na estaca, com a etapa do produto escrita."""
    w = (8 + len(txt) * 5.6) * esc; h = 13 * esc
    return (f'<path d="M{x} {y} V{y - 22 * esc:.0f}" stroke="#c9a77a" stroke-width="{1.8 * esc:.1f}"/>'
            f'<rect x="{x - w / 2:.1f}" y="{y - 22 * esc - h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{2 * esc:.1f}" fill="#f6f1e2"/>'
            f'<text x="{x}" y="{y - 22 * esc - h * .28:.1f}" text-anchor="middle" font-family="Inter, system-ui, sans-serif" font-size="{8.5 * esc:.1f}" font-weight="700" letter-spacing=".6" fill="#14504a">{txt}</text>')
def _cipo(x, y0, y1, seed):
    """Cipó pendurado com folhas em coração, entrando pelo alto do cartão."""
    rr = _r.Random(seed); out = [f'<path d="M{x} {y0} C{x - 8} {(y0 + y1) / 3:.0f} {x + 8} {(y0 + y1) * 2 / 3:.0f} {x} {y1}" stroke="#2f7a50" stroke-width="1.8" fill="none"/>']
    for k in range(int((y1 - y0) / 14)):
        yy = y0 + 10 + k * 14; lado = 1 if k % 2 else -1
        out.append(f'<path d="M{x} {yy} q{lado * 8} -8 {lado * 14} 0 q{-lado * 6} 8 {-lado * 14} 0Z" fill="{rr.choice(["#3f9a62", "#5bbf7e", "#2f7a50"])}"/>')
    return "".join(out)
def _planta(x, y, n, alt, cor, nerv, seed):
    """Planta em etapas (muda, broto, touceira): n folhas de bananeira abrindo em leque."""
    rr = _r.Random(seed); angs = [90] if n == 1 else [60 + 60 * k / (n - 1) for k in range(n)]
    return "".join(_folha_bananeira(x + rr.uniform(-3, 3), y, alt * rr.uniform(.85, 1.05), a_ + rr.uniform(-6, 6), cor, nerv) for a_ in angs)
SCENES["jardim"] = f"""<svg class="scene-art" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><radialGradient id="jd-luz" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe7a0" stop-opacity=".42"/><stop offset=".5" stop-color="#d8f0a0" stop-opacity=".14"/><stop offset="1" stop-color="#e6ffb8" stop-opacity="0"/></radialGradient></defs>
  <circle class="sun-glow jd-glow" cx="860" cy="120" r="280" fill="url(#jd-luz)"/>
  <g class="perto">
    {_estufa(600, 1010, 280, 124)}
    <path d="M604 270 H1006 V300 H604Z" fill="#4a2e1c"/><path d="M604 270 H1006" stroke="#6b4428" stroke-width="2"/>
    <g fill="#2e1c10">{"".join(f'<circle cx="{620 + k * 23}" cy="{275 + (k % 3)}" r="1.4"/>' for k in range(17))}</g>
    <g class="folhas-fundo">{_planta(668, 271, 2, 22, "#a6ecbc", "#4fb377", 1)}{_etiqueta(640, 272, "MVP")}</g>
    <g class="folhas-fundo">{_monstera(792, 271, 26, 130, "#5fc488", "#14504a", seed=7, haste_f=.6, jovem=True)}{_monstera(800, 271, 30, 92, "#6ccf94", "#14504a", seed=8, haste_f=.7, jovem=True)}{_monstera(808, 271, 24, 52, "#5fc488", "#14504a", seed=9, haste_f=.6, jovem=True)}{_etiqueta(752, 272, "BETA")}</g>
    <g class="folhas-perto"><path d="M960 271 Q966 240 978 216" stroke="#2f7a50" stroke-width="2.4" fill="none"/><path d="M966 246 q10 -6 14 2 q-8 4 -14 -2Z M970 232 q-10 -4 -13 3 q8 3 13 -3Z" fill="#3aa86a"/><path d="M974 222 l4 -6 l4 6Z" fill="#2f7a50"/>{_hibisco(978, 210, 8)}{_monstera(930, 271, 40, 140, "#3aa86a", "#14504a", seed=4, haste_f=.25)}{_monstera(940, 271, 52, 96, "#46b878", "#14504a", seed=5, haste_f=.3)}{_monstera(952, 271, 36, 48, "#58c286", "#14504a", seed=6, haste_f=.25)}{_etiqueta(872, 272, "1.0")}</g>
  </g>
</svg>"""
RESUMO.update({
    "07": ("Usar o computador e a internet com segurança, organizar arquivos e contas, usar IA no trabalho com bons pedidos e conferência, e automatizar tarefas repetidas sem programar.",
           "Using the computer and the internet safely, organising files and accounts, using AI at work with good prompts and checking, and automating repeated tasks without coding.",
           "A trabalhar com mais autonomia e menos tarefa manual, sabendo quando confiar na máquina.",
           "Working more independently and with less manual work, knowing when to trust the machine."),
    "08": ("Montar planilhas que não quebram, escolher a visualização que conta a história certa sem enganar, e modelar dados e indicadores em painéis de BI.",
           "Building spreadsheets that don't break, choosing the chart that tells the right story without misleading, and modelling data and indicators in BI dashboards.",
           "A transformar números soltos em respostas que outras pessoas entendem e usam.",
           "Turning loose numbers into answers other people understand and use."),
    "09": ("Pesquisar pessoas e desenhar interfaces, testar protótipos, priorizar o que construir com métricas de produto, e planejar e acompanhar projetos com prazos e riscos.",
           "Researching people and designing interfaces, testing prototypes, prioritising what to build with product metrics, and planning and tracking projects with deadlines and risks.",
           "A levar uma ideia do rascunho à entrega, com usuário no centro e projeto sob controle.",
           "Taking an idea from sketch to delivery, with the user at the centre and the project under control."),
    "10": ("Orçamento, juros e crédito; investir com calma, comparando risco, taxa e imposto; riscos do dia a dia, seguros e defesa contra golpes; custo, margem e preço de venda; demonstrações financeiras, fluxo de caixa e valuation; e o que uma blockchain garante e o que não garante.",
           "Budgeting, interest and credit; patient investing, comparing risk, fees and tax; everyday risks, insurance and spotting scams; cost, margin and selling price; financial statements, cash flow and valuation; and what a blockchain guarantees and what it doesn't.",
           "A decidir com números, da sua vida financeira ao valor de uma empresa, sem cair em promessa fácil.",
           "Deciding with numbers, from your own finances to what a company is worth, without falling for easy promises."),
})
TNO = {}
THEME = {"01": ("ceu", "Céu noturno", "Night sky"), "02": ("floresta", "Floresta", "Forest"), "03": ("savana", "Savana dourada", "Golden savanna"), "04": ("oceano", "Oceano", "Ocean"), "05": ("circuito", "Clareira de Lúmen", "Lúmen glade"), "06": ("campo", "Campo ao entardecer", "Meadow at dusk"), "07": ("cidade", "Cidade amanhecendo", "City at dawn"), "08": ("outono", "Bosque de outono", "Autumn woods"), "09": ("jardim", "Estufa tropical", "Tropical greenhouse"), "10": ("grafico", "Livro-caixa", "Ledger")}

POR_SLUG = {g[0]: g for g in LIVE + EMENTA_GRADE + STUDIO_GRADE}
def _cena_cel_cidade():
    rr = _r.Random(21); out = []; tops = []
    xs = [(14, 40, 44), (54, 30, 30), (84, 46, 64), (130, 34, 40), (164, 52, 72), (216, 36, 46), (252, 42, 58), (294, 52, 38)]
    for x, w, h in xs:
        tops.append(f'<rect x="{x}" y="{96 - h}" width="{w}" height="{h}" fill="#33284a"/>')
        for yy in range(96 - h + 6, 92, 9):
            for xx in range(x + 5, x + w - 5, 9):
                if rr.random() < .45: out.append(f'<rect class="{"tela" if rr.random() < .4 else "luz"}" x="{xx}" y="{yy}" width="4" height="4"/>')
    cab = _cabo(110, 32, 190, 24, 0) + _cabo(190, 24, 280, 38, 1)
    ant = (f'<path d="M110 32 v-12 M190 24 v-14 M280 38 v-12" stroke="#2f2444" stroke-width="2"/>'
           f'<circle class="pisca" cx="190" cy="9" r="2.2" fill="#ff8a6a"/><g class="wifi" fill="none" stroke="#9fd8ff" stroke-width="1.6" stroke-linecap="round"><path d="M185 4 q5 -5 10 0"/></g>')
    return ('<svg viewBox="0 0 360 96" preserveAspectRatio="xMidYMax slice"><defs><linearGradient id="cc-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb08a" stop-opacity=".15"/><stop offset="1" stop-color="#ffd2a0" stop-opacity=".9"/></linearGradient><radialGradient id="cc-sol"><stop offset="0" stop-color="#ffd08a" stop-opacity=".9"/><stop offset="1" stop-color="#ffc48a" stop-opacity="0"/></radialGradient></defs>'
            '<rect width="360" height="96" fill="url(#cc-ceu)"/><circle cx="236" cy="50" r="46" fill="url(#cc-sol)"/><circle cx="236" cy="50" r="17" fill="#ffe7b0"/>'
            f'{"".join(tops)}<g class="janelas">{"".join(out)}</g>{cab}{ant}</svg>')
def _cena_cel_outono():
    folhas = "".join(f'<path d="M{x} {y} q4 -4 8 0 q-4 4 -8 0Z" fill="{c}" transform="rotate({a} {x} {y})"/>' for x, y, c, a in ((150, 20, "#e0782e", 20), (300, 30, "#e9a23b", -30), (120, 50, "#c9531f", 40)))
    return ('<svg viewBox="0 0 360 96" preserveAspectRatio="xMidYMax slice">'
            ''
            '<path d="M0 96 V80 C80 74 200 84 360 76 V96Z" fill="#5a3016"/>'
            f'{_par(112, 88, 56, 2, "#3a1e0c")}<g>{_barras(196, 88, (16, 36, 56, 28), 9, 20, 8)}</g>{folhas}'
            '<path d="M0 96 V88 C120 86 240 90 360 87 V96Z" fill="#3a1e0c"/></svg>')
def _cena_cel_jardim():
    return ('<svg viewBox="0 0 360 96" preserveAspectRatio="xMidYMax slice">'
            
            f'{_estufa(28, 332, 82, 58, 1.8, 2)}'
            '<path d="M24 80 H336 V96 H24Z" fill="#4a2e1c"/><path d="M24 80 H336" stroke="#6b4428" stroke-width="1.6"/>'
            f'{_planta(96, 81, 2, 14, "#a6ecbc", "#4fb377", 1)}{_etiqueta(66, 82, "MVP", .9)}{_monstera(180, 81, 18, 126, "#5fc488", "#14504a", seed=7, haste_f=.6, jovem=True)}{_monstera(186, 81, 21, 90, "#6ccf94", "#14504a", seed=8, haste_f=.7, jovem=True)}{_monstera(192, 81, 17, 54, "#5fc488", "#14504a", seed=9, haste_f=.6, jovem=True)}{_etiqueta(150, 82, "BETA", .9)}'
            f'{_monstera(276, 81, 30, 122, "#46b878", "#14504a", seed=4)}{_monstera(290, 81, 33, 66, "#3aa86a", "#14504a", seed=5)}<path d="M300 81 Q306 64 318 52" stroke="#2f7a50" stroke-width="2" fill="none"/><path d="M306 66 q8 -5 11 2 q-6 3 -11 -2Z" fill="#3aa86a"/>{_hibisco(319, 47, 9)}{_etiqueta(236, 82, "1.0", .9)}'
            '</svg>')
def _cena_cel_grafico():
    f = 'font-family="Inter, system-ui, sans-serif"'
    linhas = "".join(f'<path d="M22 {y} H292"/>' for y in range(32, 122, 11))
    lanc = ""
    for k, (tp, val) in enumerate(LIVRO):
        y = 42 + k * 11
        lanc += f'<path d="M{64 + (k * 13) % 14} {y - 4} h{36 + (k * 17) % 30} m6 0 h{20 + (k * 11) % 24}" stroke="#7d8aa3" stroke-width="2" stroke-linecap="round"/>'
        lanc += f'<text x="{240 if tp == "d" else 288}" y="{y}" text-anchor="end" {f} font-size="8" font-weight="600" fill="{"#c23a2c" if tp == "d" else "#1f8a52"}">{val}</text>'
    return ('<svg viewBox="0 0 360 140" preserveAspectRatio="xMidYMax slice"><defs><radialGradient id="cg-luz"><stop offset="0" stop-color="#ffd99a" stop-opacity=".45"/><stop offset="1" stop-color="#ffd99a" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="cg-mesa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a30"/><stop offset="1" stop-color="#2e2016"/></linearGradient></defs>'
            '<path d="M0 140 L0 70 H360 V140Z" fill="url(#cg-mesa)"/><path d="M0 70 H360" stroke="#8a6440" stroke-width="1.6"/><ellipse cx="170" cy="80" rx="200" ry="70" fill="url(#cg-luz)"/>'
            '<g transform="rotate(-1 160 66)"><rect x="28" y="10" width="270" height="118" rx="4" fill="#0b0a08" opacity=".45"/><rect x="22" y="6" width="272" height="118" rx="4" fill="#e9dfc4"/>'
            f'<g fill="none" stroke="#9cb4d6" stroke-width=".8">{linhas}</g><path d="M56 8 V120" stroke="#d6483a" stroke-width="1.4"/><path d="M196 20 V120 M246 20 V120" stroke="#9cb4d6" stroke-width="1"/>'
            f'<g {f} font-size="7.5" font-weight="600" letter-spacing=".8" fill="#3a4a66"><text x="64" y="26">HISTÓRICO</text><text x="200" y="26">DÉBITO</text><text x="250" y="26">CRÉDITO</text><text x="190" y="100" text-anchor="end">TOTAL</text><text x="190" y="118" text-anchor="end">SALDO</text></g>'
            f'{lanc}'
            f'<g {f} font-size="9.5" font-weight="700"><text x="240" y="100" text-anchor="end" fill="#c23a2c">3.480</text><text x="290" y="100" text-anchor="end" fill="#1f8a52">4.730</text></g>'
            '<path d="M200 90 h42 M250 90 h42" stroke="#3a4a66" stroke-width=".8"/><path d="M200 103 h42 M250 103 h42" stroke="#3a4a66" stroke-width="1.2"/><path d="M200 106 h42 M250 106 h42" stroke="#3a4a66" stroke-width=".8"/>'
            f'<ellipse cx="268" cy="115" rx="23" ry="7.5" fill="none" stroke="#d6483a" stroke-width="1.6" transform="rotate(-4 268 115)"/><text x="268" y="119" text-anchor="middle" {f} font-size="9.5" font-weight="700" fill="#1f8a52">1.250</text></g>'
            f'<ellipse cx="318" cy="124" rx="18" ry="3.5" fill="#120c08" opacity=".45"/>{_moedas(316, 122, 5, 12, 4)}</svg>')
CENA_CEL = {"cidade": _cena_cel_cidade(), "outono": _cena_cel_outono(), "jardim": _cena_cel_jardim(), "grafico": _cena_cel_grafico()}

def _motivo(th):
    """Pequeno motivo do cenário da trilha, para o cabeçalho do grupo na coleção."""
    m = {
        "ceu": '<g fill="#fff"><circle cx="20" cy="12" r="1.6"/><circle cx="48" cy="26" r="1.2"/><circle cx="80" cy="10" r="1.8"/><circle cx="104" cy="30" r="1.2"/><circle cx="126" cy="16" r="1.5"/></g><path d="M20 12 L48 26 L80 10" stroke="#fff" stroke-opacity=".4" fill="none"/>',
        "floresta": '<g fill="#2f5a3a">' + "".join(f'<path d="M{x} 44 l10 -{h} l10 {h}Z"/>' for x, h in ((10, 26), (34, 34), (60, 22), (84, 30), (110, 24))) + '</g>',
        "savana": '<path d="M30 44 V26 M30 26 q-24 -4 -26 -8 h52 q-2 4 -26 8" stroke="#4e3714" stroke-width="3" fill="#6b4c1e"/><circle cx="112" cy="16" r="9" fill="#f2c14e"/>',
        "oceano": '<g fill="none" stroke="#7fd0e6" stroke-width="2" stroke-linecap="round"><path d="M4 22 q14 -8 28 0 t28 0 t28 0 t28 0 t28 0"/><path d="M4 34 q14 -8 28 0 t28 0 t28 0 t28 0 t28 0" stroke-opacity=".5"/></g>',
        "circuito": '<g fill="#d8ff8a">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.2" opacity="{o}"/>' for x, y, o in ((16, 20, .9), (40, 34, .6), (66, 14, .8), (92, 30, .5), (118, 18, .9))) + '</g>',
        "campo": '<g stroke="#c98a7a" stroke-width="2" stroke-linecap="round">' + "".join(f'<path d="M{x} 44 q2 -10 {(-1) ** x * 4} -{14 + x % 9}"/>' for x in range(8, 136, 9)) + '</g>',
        "cidade": '<circle cx="94" cy="30" r="10" fill="#ffd9a0"/><g fill="#33284a">' + "".join(f'<rect x="{x}" y="{44 - h}" width="{w}" height="{h}"/>' for x, w, h in ((8, 18, 18), (28, 14, 28), (44, 20, 22), (66, 16, 34), (84, 22, 20), (108, 18, 28))) + '</g><g fill="#9fd8ff"><rect x="70" y="16" width="3" height="3"/><rect x="48" y="28" width="3" height="3"/><rect x="112" y="22" width="3" height="3"/></g><path d="M74 10 v-6" stroke="#33284a" stroke-width="2"/>',
        "outono": '<g fill="#3a1e0c"><path d="M18 44 V30" stroke="#3a1e0c" stroke-width="3"/></g><g fill="#e0782e"><circle cx="12" cy="24" r="8"/><circle cx="24" cy="22" r="9"/><circle cx="18" cy="14" r="8" fill="#e9a23b"/></g>' + "".join(f'<path d="M{42 + k * 22} 44 V{44 - h + 4} q8 -8 16 0 V44Z" fill="{c}"/>' for k, (h, c) in enumerate(((12, "#c9531f"), (24, "#e0782e"), (34, "#e9a23b"), (18, "#d8662a")))) + '<path d="M36 8 V45 H132" stroke="#f6d39a" stroke-width="1.6" fill="none"/>',
        "jardim": '<path d="M14 40 V24 Q70 -2 126 24 V40" fill="#d8fff0" fill-opacity=".1" stroke="#d8f5e4" stroke-opacity=".7" stroke-width="1.6"/><path d="M14 24 H126 M42 40 V12 M70 40 V8 M98 40 V12" stroke="#d8f5e4" stroke-opacity=".35"/><rect x="8" y="38" width="124" height="8" fill="#4a2e1c"/>' + _planta(40, 39, 2, 12, "#a6ecbc", "#4fb377", 1) + _planta(70, 39, 3, 18, "#5fc488", "#2f7a50", 2) + _planta(102, 39, 4, 26, "#3aa86a", "#246240", 3) + _hibisco(112, 18, 4),
        "grafico": f'<rect x="6" y="4" width="128" height="40" rx="3" fill="#f3ead2"/><path d="M22 4 V44" stroke="#d6483a" stroke-width="1.4"/><g stroke="#9cb4d6"><path d="M6 16 H134 M6 26 H134 M6 36 H134"/></g><path d="M30 21 h40" stroke="#7d8aa3" stroke-width="2"/><path d="M96 21 h16" stroke="#c23a2c" stroke-width="2"/><path d="M30 31 h30" stroke="#7d8aa3" stroke-width="2"/><path d="M112 31 h16" stroke="#1f8a52" stroke-width="2"/><ellipse cx="116" cy="40" rx="14" ry="4" fill="none" stroke="#d6483a" stroke-width="1.4"/>{_moedas(12, 44, 2, 7, 2.6)}',
    }[th]
    return f'<svg class="grupo-motivo" viewBox="0 0 140 48" aria-hidden="true">{m}</svg>'

def grupo_core(t):
    gs = [POR_SLUG[sl[0]] for sl in t[5]]
    nl = sum(1 for g in gs if g[12])
    n = len(gs); jp, je = (f"{n} jogos", f"{n} games") if n > 1 else ("1 jogo", "1 game")
    st = (f"{jp} · {nl} no ar", f"{je} · {nl} live") if nl else (f"{jp} · ementas no ar", f"{je} · syllabi online")
    studio = t in TRACKS_STUDIO
    cards = chr(10).join(poster(NUM[g[0]], g, True, wide=(not studio and len(gs) % 2 == 1 and g is gs[-1]), no=f"Nº {NUM[g[0]]:02d} · Studio" if studio else None) for g in gs)
    return f'''        <div class="grupo grupo-{THEME[t[0]][0]}" id="grupo-{t[0]}" style="--tc:{TAG[THEME[t[0]][0]]}">
          <div class="grupo-h"><span class="grupo-n">{t[0]}</span><div>{T(t[1], t[2], "h3")}{T(st[0], st[1], "p")}</div>{_motivo(THEME[t[0]][0])}</div>
          <div class="posters-big{' tres' if studio and len(gs) % 3 == 0 else ''}">
{cards}
          </div>
        </div>'''

def track(t):
    num, tpt, ten, dpt, den, route, extra, xpt, xen = t
    chips = "".join(f'<a class="chip{" live" if G[s][12] else (" por-vir" if s in FUT else "")}" href="#{s}" style="--c:{G[s][3]}"><img src="{icone(s)}" alt="" width="18" height="18">{G[s][1]}</a>' for s in extra)
    prox = [f[1] for f in PROXIMOS if f[0] == num]
    paradas = route + [[sl] for sl in prox]
    stops = "".join(stop(r, k, num) for k, r in enumerate(paradas))
    # nove paradas ou mais não cabem numa fileira só no computador: a trilha dá a volta e segue numa segunda fileira, da direita para a esquerda
    longa = len(paradas) > 8; meia = (len(paradas) + 1) // 2
    if longa:
        for k in range(len(paradas)):
            pos = f"--fila:{1 if k < meia else 2};--col:{k + 1 if k < meia else 2 * meia - k}"
            volta = ' class="volta"' if k in (meia - 1, meia) else ""
            stops = stops.replace(f'<li style="--i:{k}">', f'<li{volta} style="--i:{k};{pos}">', 1)
    nvivo = sum(1 for r in route for sl in r if G[sl][12])
    th, tlp, tle = THEME[num]
    bubbles = "".join(f'<i style="--x:{(k * 29 + 7) % 100}%;--t:{6 + (k * 5) % 7}s;--dl:{-(k * 1.3):.1f}s;--s:{3 + k % 4}px"></i>' for k in range(14)) if th == "oceano" else ""
    motes = "".join(f'<i style="--x:{(k * 31 + 11) % 100}%;--y:{(k * 47) % 80 + 10}%;--t:{7 + (k * 3) % 6}s;--dl:{-(k * 1.7):.1f}s"></i>' for k in range(10)) if th == "floresta" else ""
    flies = "".join(f'<b style="--x:{(k * 23 + 5) % 100}%;--y:{(k * 41) % 70 + 12}%;--t:{5 + (k * 3) % 5}s;--dl:{-(k * 1.1):.1f}s"></b>' for k in range(16)) if th == "circuito" else ""
    leaves = "".join(f'<i style="--x:{(56, 60, 77, 80, 86, 90)[k % 6]}%;--t:{9 + (k * 5) % 6}s;--dl:{-(k * 1.6):.1f}s;--c:{("#e0782e", "#e9a23b", "#c9531f")[k % 3]}"></i>' for k in range(8)) if th == "outono" else ""
    borb = ""
    return f'''      <li class="track theme-{th}" id="trilha-{num}">
        <div class="scene" aria-hidden="true">{SCENES[th]}<div class="particles">{bubbles}{motes}{flies}{leaves}{borb}</div></div>
        <div class="track-head"><span class="tno">{TNO.get(num, num)}</span><div>{T(tlp, tle, "span", "theme-tag")}{T(tpt, ten, "h3")}{T(dpt, den)}<div class="resumo-trilha"><div>{T("O que você aprende", "What you learn", "b")}{T(RESUMO[num][0], RESUMO[num][1], "span")}</div><div>{T("Aonde você chega", "Where you get", "b")}{T(RESUMO[num][2], RESUMO[num][3], "span")}</div></div><p class="conta-trilha">{T(f"{len(route)} jogo" + ("s" if len(route) > 1 else ""), f"{len(route)} game" + ("s" if len(route) > 1 else ""), "span")}{T(f"{nvivo} no ar", f"{nvivo} live", "span", "vivo") if nvivo else ""}{T(f"+ {len(prox)} em breve", f"+ {len(prox)} coming soon", "span") if prox else ""}</p></div></div>
        <div class="route-wrap"><svg class="path" aria-hidden="true"><path class="p-base"/><path class="p-flow" pathLength="1"/><circle class="fly" r="4"/></svg><ol class="route{" longa" if longa else ""}" style="--n:{meia if longa else len(paradas)}">{stops}</ol></div>
        {f'<div class="cena-cel" aria-hidden="true">{CENA_CEL[th]}</div>' if th in CENA_CEL else ""}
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
<link rel="stylesheet" href="css/code-fauna.css?v=26">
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
  <div class="corner tl">Nº 01 — {N_ULTIMO}</div>
  <div class="corner tr" data-pt="Edição 2026 · PT / EN" data-en="2026 edition · PT / EN">Edição 2026 · PT / EN</div>
  <div class="hero-in">
    {MARK}
    <h1><span>Code</span> <em>Fauna</em></h1>
    <p class="claim" lang="en">Different worlds. Different languages. One journey.</p>
    {T(f"{N_TOTAL} jogos gratuitos e open source para aprender tecnologia jogando, em dez trilhas: {N_CORE} cursos profissionais e {N_STUDIO} experiências Studio. Cada um é um mundo com mascote, arte e história próprios.", f"{N_TOTAL} free, open source games to learn tech by playing, in ten tracks: {N_CORE} professional courses and {N_STUDIO} Studio experiences. Each one is a world with its own mascot, art and story.", "p", "sub")}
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
      {T(f"Os {N_TOTAL} jogos estão em dez trilhas: seis de cursos profissionais e quatro de experiências Studio. A ordem é uma sugestão: cada jogo é uma porta de entrada independente e você pode começar por onde quiser. No fim de quatro trilhas já aparecem nove jogos da próxima leva, com a ementa aberta.", f"The {N_TOTAL} games sit in ten tracks: six of professional courses and four of Studio experiences. The order is a suggestion: each game is an independent way in, and you can start wherever you like. Nine games from the next batch already appear at the end of four tracks, with their syllabus open.", "p", "note")}
      <p class="legend"><span><i class="on"></i>{T("no ar", "live", "span")}</span><span><i class="por-vir"></i>{T("em breve: por enquanto só a ementa", "coming soon: only the syllabus for now", "span")}</span></p>
      <ol class="tracks">
{chr(10).join(track(t) for t in TRACKS)}
      </ol>
      {T("Trilhas Studio", "Studio tracks", "h3", "sub-h tematicas-h")}
      {T("Experiências mais curtas e sem pré-requisitos, para o dia a dia e o trabalho. Dá para jogar antes, durante ou depois dos cursos.", "Shorter experiences with no prerequisites, for everyday life and work. Play them before, during or after the courses.", "p", "note")}
      <ol class="tracks tematicas">
{chr(10).join(track(t) for t in TRACKS_STUDIO)}
      </ol>
    </div>
  </section>

  <canvas class="px borda-px" data-de="#15231a" data-para="#0d1611" data-tipo="po" aria-hidden="true"></canvas>
  <section id="jogos" class="games" aria-labelledby="t-jogos">
    <div class="wrap">
      {T("A coleção", "The collection", "p", "eyebrow")}
      <h2 id="t-jogos" class="display" data-pt="{N_TOTAL} jogos, dois jeitos de aprender." data-en="{N_TOTAL} games, two ways to learn.">{N_TOTAL} jogos, dois jeitos de aprender.</h2>
      {T(f"São {N_CORE} cursos profissionais de tecnologia, em seis trilhas, e {N_STUDIO} experiências Studio, mais curtas e sem pré-requisitos, em quatro trilhas. Escolha um grupo para ver os jogos dele. Já estão no ar {len(LIVE)} cursos e {len(LIVE_STUDIO)} experiências; os demais já têm a ementa publicada ou o GDD.", f"There are {N_CORE} professional tech courses, in six tracks, and {N_STUDIO} Studio experiences, shorter and with no prerequisites, in four tracks. Pick a group to see its games. {len(LIVE)} courses and {len(LIVE_STUDIO)} experiences are already live; the rest have their syllabus or GDD online.", "p", "note")}
      <div class="abas" role="tablist" aria-label="Grupos de jogos" data-aria-pt="Grupos de jogos" data-aria-en="Game groups">
        <button type="button" class="aba" role="tab" id="aba-core" aria-controls="core" aria-selected="true"><span class="aba-n">{N_CORE}</span><span class="aba-txt"><b data-pt="Cursos profissionais" data-en="Professional courses">Cursos profissionais</b><small data-pt="Programação, dados, infraestrutura e eletrônica, nas seis trilhas" data-en="Programming, data, infrastructure and electronics, in the six tracks">Programação, dados, infraestrutura e eletrônica, nas seis trilhas</small></span></button>
        <button type="button" class="aba" role="tab" id="aba-studio" aria-controls="studio" aria-selected="false" tabindex="-1"><span class="aba-n">{N_STUDIO}</span><span class="aba-txt"><b data-pt="Experiências Studio" data-en="Studio experiences">Experiências Studio</b><small data-pt="Trabalho digital, análise, produto e finanças, nas quatro trilhas Studio" data-en="Digital work, analysis, product and finance, in the four Studio tracks">Trabalho digital, análise, produto e finanças, nas quatro trilhas Studio</small></span></button>
      </div>
      <div class="painel" role="tabpanel" id="core" aria-labelledby="aba-core">
        <span id="o-que-vem" class="ancora" aria-hidden="true"></span>
        <nav class="ir-trilha" aria-label="Ir para a trilha" data-aria-pt="Ir para a trilha" data-aria-en="Go to track">{"".join(f'<a href="#grupo-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><b>{t[0]}</b>{T(t[1], t[2], "span")}</a>' for t in TRACKS)}</nav>
{chr(10).join(grupo_core(t) for t in TRACKS)}
      </div>
      <div class="painel" role="tabpanel" id="studio" aria-labelledby="aba-studio">
        <div class="grupo-h">
          <div>{T("Experiências Studio", "Studio Experiences", "h3")}{T(f"Quatro trilhas próprias, sem pré-requisitos, para jogar antes, durante ou depois dos cursos. {len(LIVE_STUDIO)} de {N_STUDIO} no ar.", f"Four tracks of their own, with no prerequisites, to play before, during or after the courses. {len(LIVE_STUDIO)} of {N_STUDIO} live.", "p")}</div>
        </div>
        <nav class="ir-trilha" aria-label="Ir para a trilha" data-aria-pt="Ir para a trilha" data-aria-en="Go to track">{"".join(f'<a href="#grupo-{t[0]}" style="--c:{TAG[THEME[t[0]][0]]}"><b>{t[0]}</b>{T(t[1], t[2], "span")}</a>' for t in TRACKS_STUDIO)}</nav>
{chr(10).join(grupo_core(t) for t in TRACKS_STUDIO)}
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
    var hs = document.querySelectorAll('.painel .grupo > .grupo-h');
    if (hs.length) {{
      var abas = document.querySelector('.abas');
      var tick = function () {{
        var lim = abas.getBoundingClientRect().bottom;
        hs.forEach(function (h) {{
          var r = h.getBoundingClientRect();
          var sai = lim - r.top;
          var op = sai > 1 ? Math.max(0, 1 - sai / (r.height * .3)).toFixed(2) : '';
          for (var i = 0; i < h.children.length; i++) h.children[i].style.opacity = op;
          h.style.setProperty('--fx', op === '' ? 1 : op);
        }});
      }};
      addEventListener('scroll', tick, {{ passive: true }}); addEventListener('resize', tick); tick();
    }}
  }})();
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
        var vertical = Math.abs(pts[1][0] - pts[0][0]) < Math.abs(pts[1][1] - pts[0][1]);
        var d = 'M' + pts[0][0] + ' ' + pts[0][1];
        for (var i = 1; i < pts.length; i++) {{
          var a = pts[i - 1], b = pts[i], sway = (i % 2 ? 1 : -1) * 26;
          if (vertical) {{ var dy = (b[1] - a[1]) / 2; d += ' C' + (a[0] + sway) + ' ' + (a[1] + dy) + ' ' + (b[0] + sway) + ' ' + (b[1] - dy) + ' ' + b[0] + ' ' + b[1]; }}
          else if (Math.abs(b[0] - a[0]) < 30) {{ var fora = Math.min(100, (W - a[0]) * 1.5); d += ' C' + (a[0] + fora) + ' ' + a[1] + ' ' + (b[0] + fora) + ' ' + b[1] + ' ' + b[0] + ' ' + b[1]; }}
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
if CONFERIR:
    if open(OUT, encoding="utf-8").read() != page:
        sys.exit(f"{OUT} está desatualizado: rode python3 ferramentas/gerar_pagina.py")
    print(f"{OUT} em dia.")
else:
    open(OUT, "w", encoding="utf-8").write(page)
