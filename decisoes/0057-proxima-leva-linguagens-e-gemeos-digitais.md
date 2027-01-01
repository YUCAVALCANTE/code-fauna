# 0057 · Próxima leva: mais quatro jogos com ementa nas trilhas 02 e 06

- **Data:** 01/01/2027
- **Situação:** ementas pedidas por Yury Cavalcante; ordem dentro da trilha proposta na entrega
- **Produtos afetados:** página da coleção (/code-fauna/), README, checagem diária

## Contexto

Tamarin.cs, Cheetah.go, Frog.kt e Dolphin.xr têm a ementa publicada, em português e inglês, com mapa, arte própria e uma missão para jogar. Os jogos ainda não foram desenvolvidos.

## Decisão

Os quatro seguem a regra da [decisão 0041](0041-proxima-leva-nas-trilhas.md): fim da trilha do assunto, selo "em breve" e link direto para a ementa.

| Trilha | Jogo | Assunto | Mascote | Ementa |
|---|---|---|---|---|
| 02 · Programação | Tamarin.cs | C# e criação de jogos | Mico-leão-dourado | [abrir](https://yucavalcante.com/tamarin-cs/) |
| 02 · Programação | Cheetah.go | Go (Golang) e concorrência | Guepardo | [abrir](https://yucavalcante.com/cheetah-go/) |
| 02 · Programação | Frog.kt | Kotlin e Android com Jetpack Compose | Perereca-de-olhos-vermelhos | [abrir](https://yucavalcante.com/frog-kt/) |
| 06 · Infra, segurança e dispositivos | Dolphin.xr | Gêmeos digitais, RA e RV: Three.js e WebXR | Golfinho-rotador | [abrir](https://yucavalcante.com/dolphin-xr/) |

- **Por que a trilha 06 para o Dolphin.xr:** o curso liga uma cópia digital a sensores de um lugar real, perto do que Firefly.ino e Eel.grid ensinam.
- **Sem número:** a coleção continua com 49 jogos. A próxima leva passa de nove para treze.

## Impactos

- **Gerador:** quatro linhas novas na lista `PROXIMOS` de `ferramentas/gerar_pagina.py`.
- **Checagem diária:** passa a conferir também as quatro ementas novas.
