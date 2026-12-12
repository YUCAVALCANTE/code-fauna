# 0003 · Ampliação da coleção para dez jogos

- **Data:** 12/12/2026
- **Situação:** aprovada por Yury Cavalcante (documento mestre v2.0)
- **Produtos afetados:** todos; seis produtos novos

## Situação anterior

O documento mestre v1.0 definia quatro jogos: Coral.py, Silk.web, Hermit.rs e Sepia.lab, com roadmap em marcos A a F.

## Decisão

O documento mestre v2.0 amplia a coleção para dez jogos, com um GDD conceitual v1.0 para cada novo produto:

| Jogo | Competência | Mascote e arte |
|---|---|---|
| Mole.sql | Bancos de dados e SQL | Toupeira · Ilustração lateral 2D |
| Beaver.flow | Engenharia de dados | Castor · Diorama 3D |
| Mantis.sec | Segurança cibernética defensiva | Louva-a-deus · Cyberpunk neon noir |
| Tern.net | Redes de computadores | Andorinha-do-mar · Minimalismo geométrico |
| Raven.sh | Linux, Git e DevOps | Corvo · Retrocomputação CRT |
| Nautilus.math | Matemática computacional | Náutilo · Arte generativa |

A v2.0 também acrescenta:

- **Trilhas integradas** (desenvolvimento de software, dados e IA, sistemas e infraestrutura), como sugestão e não como pré-requisito.
- **Fronteiras entre competências**, para evitar sobreposição entre os jogos.
- **Projeto transversal opcional**, o "Observatório conectado".
- **Roadmap em cinco fases**: I Foundations (Coral.py, Silk.web, Sepia.lab), II Data (Mole.sql, Beaver.flow), III Engineering (Hermit.rs, Raven.sh), IV Systems (Tern.net, Mantis.sec) e V Mathematics (Nautilus.math).

## Justificativa

Cobrir as áreas centrais da ciência da computação, da persistência de dados à infraestrutura e à matemática, mantendo cada jogo como porta de entrada independente.

## Impactos

- O roadmap por marcos A a F da v1.0 é substituído pelas cinco fases da v2.0. A posição do Hermit.rs muda: na v1.0 era o último protótipo (marco E); na v2.0 entra na fase III, depois de Mole.sql e Beaver.flow.
- O site da coleção mostra os dez jogos. Os que ainda não têm versão jogável aparecem como "Em breve" e são lançados aos poucos. Nenhum caminho novo (`/mole-sql/` etc.) é publicado antes de existir, como pede a seção 18.
- A v1.0 do documento mestre fica em `docs/historico/` para consulta.
- Continuam em aberto: marcas, licenças dos novos jogos, ordem final e capacidade de manutenção (seção 18).

## Validação

Cada jogo novo avança de conceito a protótipo só depois de cumprir o "recorte inicial e critérios de validação" do próprio GDD.
