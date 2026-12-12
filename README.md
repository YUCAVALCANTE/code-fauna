# Code Fauna

**Different worlds. Different languages. One journey.**
*Mundos diferentes. Linguagens diferentes. Uma só jornada.*

A Code Fauna é uma iniciativa independente de educação tecnológica: uma coleção de jogos gratuitos, bilíngues (PT/EN) e open source para aprender programação, desenvolvimento web, engenharia de software, ciência de dados e inteligência artificial. Cada jogo tem seu próprio universo, mascote e direção artística.

**Site:** https://yucavalcante.com/code-fauna/

*English below.*

## A coleção

| Jogo | O que ensina | Linguagem artística | Situação | Repositório |
|---|---|---|---|---|
| **Coral.py** | Python, do `print` a dados | Pixel Art 8-bit | Publicado · [jogar](https://yucavalcante.com/coral-py/) | [coral-py](https://github.com/YUCAVALCANTE/coral-py) |
| **Silk.web** | HTML, CSS e JavaScript | Isométrico vetorial 2.5D | Em desenvolvimento, já jogável · [jogar](https://yucavalcante.com/silk-web/) | [silk-web](https://github.com/YUCAVALCANTE/silk-web) |
| **Sepia.lab** | Lógica, dados e IA | Ilustração científica retrofuturista | Conceito | ainda não criado |
| **Hermit.rs** | Rust e engenharia de software | Low-poly 3D industrial | Conceito | ainda não criado |

A situação do Silk.web diverge do documento mestre v1.0, que o trata como conceito. Veja [decisoes/0002](decisoes/0002-situacao-do-silk-web.md).

## O que tem neste repositório

```
docs/
  documento-mestre.md     visão, marca, filosofia, governança e roadmap (referência oficial)
  project-overview.md     resumo institucional
  gdd/                    um GDD conceitual por jogo
decisoes/                 registro de decisões: o que mudou, por quê e o que afeta
index.html, img/          a página yucavalcante.com/code-fauna/
```

Os documentos foram convertidos dos originais em Word (versão 1.0, dezembro de 2026) sem mudança de conteúdo.

### Hierarquia dos documentos

1. O **documento mestre** define a identidade e os princípios comuns.
2. Os **GDDs** detalham cada jogo.
3. O **repositório publicado de cada jogo** é a referência do que de fato existe.

Divergências são registradas em `decisoes/`, nunca corrigidas em silêncio.

## Contribuir

Correções, traduções, sugestões de exercícios e relatos de problemas são bem-vindos. Problemas de um jogo vão para o repositório dele; propostas que afetam a coleção inteira vão para as issues daqui. Mudanças de escopo, arquitetura ou identidade precisam de um registro em `decisoes/`.

## Licenças

Os jogos publicados usam MIT para o código e CC BY 4.0 para o conteúdo das lições. A licença dos documentos deste repositório e dos jogos novos ainda está em aberto (veja o documento mestre, seção 09).

---

## English

Code Fauna is an independent tech-education initiative: a collection of free, bilingual (PT/EN), open-source games to learn programming, web development, software engineering, data science and AI. Each game has its own world, mascot and art direction.

- **Coral.py**: Python, 8-bit pixel art. Published.
- **Silk.web**: HTML, CSS and JavaScript, 2.5D isometric vector. In development, playable.
- **Sepia.lab**: logic, data and AI, retro-futuristic scientific illustration. Concept.
- **Hermit.rs**: Rust and software engineering, industrial low-poly 3D. Concept.

This repository holds the master document, the game design documents (in Portuguese for now) and the decision log. Licensing for these documents and for the new games is still open.
