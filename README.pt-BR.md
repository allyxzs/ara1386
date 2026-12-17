<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1386" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1386" width="120"></p>

# ARA 1386 — Guia de Cidades Históricas

**Histórias e roteiros a pé por cidades históricas, pedra por pedra — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1386/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1386 conta as histórias de uma cidade histórica e monta um roteiro a pé pelas suas paradas (fortes, largos, igrejas, museus, ruas antigas, mercados, pontes, teatros, casas). Ordene o roteiro cronologicamente, para a cidade se narrar do mais antigo ao mais novo, ou pela caminhada mais curta (vizinho mais próximo, com início opcional). Calcula distância e tempo de caminhada a 4,5 km/h tranquilos, tempo de visitas, duração total e se cabe em meio dia, um dia inteiro ou dois, além do arco de anos, paradas por tipo e por século e o maior trecho.

- Mapa de roteiro em calçamento ocre com pedras numeradas; clique numa pedra ou num passo para ler a história
- Histórias por parada em inglês, português e espanhol
- Gráfico de linha do tempo gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1386](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. (Python 3, só biblioteca padrão)

```bash
./bin/ara1386 demo
./bin/ara1386 demo --lang pt
./bin/ara1386 roteiro exemplo/cidade.json
./bin/ara1386 grafico assets/grafico.svg
./bin/ara1386 serve   # http://127.0.0.1:13860
make check
```

## Demo determinística

```text
ARA 1386 — Guia de Cidades Históricas (demo, 2026-12-17)
Vila do Calçamento
1. Forte do Morro     fort     1698  visit   50 min  leg      0 m
   O forte do morro vigiava a travessia do rio; toda rua posterior da vila ainda se curva para o seu portão.
2. Largo da Matriz    square   1712  visit   25 min  leg    261 m
8. Teatro da Vila     theatre  1897  visit   45 min  leg    146 m
8 stops · 199 years (1698–1897) · walk 1257 m (17 min) · visit 260 min · total 277 min · half_day
```

## Entrada de exemplo

Veja [`exemplo/cidade.json`](exemplo/cidade.json) — vila fictícia com dados fixos (data de referência 2026-12-17), totalmente offline. Cada parada tem `name`, `type`, `year`, `x_m`/`y_m` numa grade local em metros, `visit_min` e, opcionalmente, `story` ou `story_en`/`story_pt`/`story_es`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1386","porta":13860}` |
| GET | `/api/demo` | roteiro da demo determinística |
| POST | `/api/roteiro` | monta roteiro de `{"city":"...","order":"chrono","stops":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Histórias e coordenadas são as que você fornece; a vila da demo, Vila do Calçamento, é fictícia e sua grade é ilustrativa. As distâncias são linhas retas entre paradas, não navegação rua a rua. Confira horários, acessibilidade e segurança no local — isto **não** substitui órgãos oficiais de patrimônio, mapas nem guias locais.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
