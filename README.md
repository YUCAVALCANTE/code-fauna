<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="img/logo-escura.svg"><img src="img/logo.svg" alt="Code Fauna" width="360"></picture></p>

# Code Fauna

**Different worlds. Different languages. One journey.**
*Mundos diferentes. Linguagens diferentes. Uma só jornada.*

A Code Fauna é uma iniciativa independente de educação tecnológica: onze universos interativos, gratuitos, bilíngues (PT/EN) e open source para aprender ciência da computação, da lógica à inteligência artificial, da programação à infraestrutura e à matemática. Cada jogo tem seu próprio universo, mascote e direção artística.

**Site:** https://yucavalcante.com/code-fauna/

*English below.*

## A coleção

| Jogo | O que ensina | Mascote e arte | Situação | Documento | Repositório |
|---|---|---|---|---|---|
| **Coral.py** | Python e análise de dados | Cobra-coral · Pixel Art 8-bit | Publicado · [jogar](https://yucavalcante.com/coral-py/) | [GDD](docs/gdd/coral-py.md) | [coral-py](https://github.com/YUCAVALCANTE/coral-py) |
| **Silk.web** | HTML, CSS e JavaScript | Aranha · Isométrico vetorial 2.5D | Em desenvolvimento, já jogável · [jogar](https://yucavalcante.com/silk-web/) | [GDD](docs/gdd/silk-web.md) | [silk-web](https://github.com/YUCAVALCANTE/silk-web) |
| **Sepia.lab** | Lógica, dados e IA | Sépia · Retrofuturismo científico | Versão 1.0: 18 mundos · [jogar](https://yucavalcante.com/sepia-lab/) | [GDD](docs/gdd/sepia-lab.md) | [sepia-lab](https://github.com/YUCAVALCANTE/sepia-lab) |
| **Mole.sql** | Bancos de dados e SQL | Toupeira · Ilustração lateral 2D | Em breve | [GDD](docs/gdd/mole-sql.md) | — |
| **Beaver.flow** | Engenharia de dados | Castor · Diorama 3D | Em breve | [GDD](docs/gdd/beaver-flow.md) | — |
| **Hermit.rs** | Rust e engenharia de software | Caranguejo-eremita · Low-poly 3D industrial | Versão 1.0: 12 setores · [jogar](https://yucavalcante.com/hermit-rs/) | [GDD](docs/gdd/hermit-rs.md) | [hermit-rs](https://github.com/YUCAVALCANTE/hermit-rs) |
| **Raven.sh** | Linux, Git e DevOps | Corvo · Retrocomputação CRT | Em breve | [GDD](docs/gdd/raven-sh.md) | — |
| **Tern.net** | Redes de computadores | Andorinha-do-mar · Minimalismo geométrico | Em breve | [GDD](docs/gdd/tern-net.md) | — |
| **Mantis.sec** | Segurança cibernética defensiva | Louva-a-deus · Cyberpunk neon noir | Em breve | [GDD](docs/gdd/mantis-sec.md) | — |
| **Nautilus.math** | Matemática computacional | Náutilo · Arte generativa | Em breve | [GDD](docs/gdd/nautilus-math.md) | — |
| **Finch.stat** | Estatística: descrição, probabilidade, inferência e decisão | Tentilhão · Caderno naturalista interativo | Em breve · ementa em construção | [GDD](docs/gdd/finch-stat.md) | [finch-stat](https://github.com/YUCAVALCANTE/finch-stat) |

Os jogos são lançados aos poucos. "Em breve" quer dizer que o jogo tem GDD conceitual e ainda não tem versão jogável. A ordem de lançamento segue as fases do [documento mestre](docs/documento-mestre.md) (seção 17) e pode mudar conforme os testes.

O Finch.stat chegou depois do documento mestre v2.0 e é o 11º jogo da coleção ([decisão 0011](decisoes/0011-finch-stat-decimo-primeiro-jogo.md)).

O Silk.web foi além do recorte inicial do GDD; o que ele já tem e o que ainda falta estão em [decisoes/0004](decisoes/0004-silk-web-alem-do-gdd.md).

## Studio Experiences

Projetos especiais da Code Fauna, fora das trilhas e sem pré-requisitos. Dá para jogar antes, durante ou depois dos jogos da coleção.

| Projeto | O que ensina | Mascote e arte | Situação | Documento |
|---|---|---|---|---|
| **Morpho.ux** | Design de interfaces e experiência (UI/UX), sem exigir código | Borboleta-azul · Ilustração editorial modular | Protótipo: 4 missões · [jogar](https://yucavalcante.com/morpho-ux/) | [GDD](docs/gdd/morpho-ux.md) · [morpho-ux](https://github.com/YUCAVALCANTE/morpho-ux) |

A categoria foi criada na [decisão 0008](decisoes/0008-morpho-ux-studio-experiences.md).

## Trilhas sugeridas

Cada jogo é uma porta de entrada independente; as trilhas são sugestões, não pré-requisitos.

- **Desenvolvimento de software:** Coral.py ou Sepia.lab → Silk.web → Hermit.rs → Raven.sh, com Tern.net e Mantis.sec para ampliar.
- **Dados e inteligência artificial:** Coral.py e Sepia.lab → Mole.sql → Beaver.flow, com Nautilus.math e Finch.stat em paralelo.
- **Sistemas e infraestrutura:** Raven.sh → Tern.net → Mantis.sec, complementada por Hermit.rs.

## O que tem neste repositório

```
docs/
  documento-mestre.md     visão, marca, filosofia, trilhas, governança e roadmap (v2.0, referência oficial)
  project-overview.md     resumo institucional (v1)
  gdd/                    um GDD conceitual por jogo
  historico/              versões anteriores dos documentos
decisoes/                 registro de decisões: o que mudou, por quê e o que afeta
index.html, css/, img/    a página yucavalcante.com/code-fauna/ (img/jogos/ tem o ícone de cada jogo)
ferramentas/              gerar_pagina.py gera o index.html; para lançar um jogo, preencha o link dele e rode de novo
```

Os documentos foram convertidos dos originais em Word sem mudança de conteúdo.

### Hierarquia dos documentos

1. O **documento mestre** define a identidade e os princípios comuns.
2. Os **GDDs** detalham cada jogo.
3. O **repositório publicado de cada jogo** é a referência do que de fato existe.

Divergências são registradas em `decisoes/`, nunca corrigidas em silêncio.

## Contribuir

Correções, traduções, sugestões de exercícios e relatos de problemas são bem-vindos. Problemas de um jogo vão para o repositório dele; propostas que afetam a coleção inteira vão para as issues daqui. Mudanças de escopo, arquitetura ou identidade precisam de um registro em `decisoes/`.

## Licenças

A Code Fauna é open source e gratuita, e quer continuar assim. As licenças foram escolhidas para que ninguém feche ou venda o trabalho ([decisão 0009](decisoes/0009-licencas-da-colecao.md)):

- **Código** (jogos, página e ferramentas): [AGPL-3.0](LICENSE). Quem copiar ou modificar, mesmo só hospedando num site, precisa manter o código aberto sob a mesma licença.
- **Conteúdo** (lições, missões, textos, arte e estes documentos): [CC BY-NC-SA 4.0](LICENSE-CONTEUDO). Pode usar em aulas e projetos sem fins lucrativos, citando a fonte; não pode vender.
- **Nomes e logos**: não são abertos. Veja a [política de marca](MARCA.md).

Versões publicadas antes de 12/12/2026 sob MIT e CC BY 4.0 continuam valendo sob essas licenças.

---

## English

Code Fauna is an independent tech-education initiative: eleven free, bilingual (PT/EN), open-source interactive worlds to learn computer science, from logic to AI, from programming to infrastructure and mathematics.

- **Coral.py**: Python and data analysis. Published.
- **Silk.web**: HTML, CSS and JavaScript. In development, playable.
- **Sepia.lab**: logic, data and AI. Version 1.0: all 18 worlds playable.
- **Hermit.rs**: Rust and software engineering. Version 1.0: all 12 sectors playable.
- **Coming soon:** Mole.sql (databases and SQL), Beaver.flow (data engineering), Raven.sh (Linux, Git and DevOps), Tern.net (computer networks), Mantis.sec (defensive cybersecurity), Nautilus.math (computational mathematics) and Finch.stat (statistics).

- **Studio Experiences** (special projects outside the tracks): Morpho.ux (interface and experience design, no code required). Prototype: 4 playable missions.

Games are released gradually. This repository holds the master document (v2.0), the game design documents (in Portuguese for now) and the decision log. Code is AGPL-3.0, content is CC BY-NC-SA 4.0 (no commercial use), and the names and logos are protected by the [trademark policy](MARCA.md).
