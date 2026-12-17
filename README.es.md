<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1386" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1386" width="120"></p>

# ARA 1386 — Guía de Ciudades Históricas

**Historias y rutas a pie por pueblos históricos, piedra a piedra — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1386/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1386 cuenta las historias de un pueblo histórico y crea una ruta a pie por sus paradas (fuertes, plazas, iglesias, museos, calles antiguas, mercados, puentes, teatros, casas). Ordena la ruta cronológicamente, para que el pueblo se narre de lo más antiguo a lo más nuevo, o por la caminata más corta (vecino más cercano, con inicio opcional). Calcula distancia y tiempo de caminata a 4,5 km/h tranquilos, tiempo de visitas, duración total y si cabe en medio día, un día entero o dos, además del arco de años, paradas por tipo y por siglo y el tramo más largo.

- Mapa de ruta sobre empedrado ocre con piedras numeradas; haz clic en una piedra o un paso para leer su historia
- Historias por parada en inglés, portugués y español
- Gráfico de línea de tiempo generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1386](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1386 demo
./bin/ara1386 demo --lang es
./bin/ara1386 roteiro exemplo/cidade.json
./bin/ara1386 grafico assets/grafico.svg
./bin/ara1386 serve   # http://127.0.0.1:13860
make check
```

## Demo determinista

```text
ARA 1386 — Guía de Ciudades Históricas (demo, 2026-12-17)
Vila do Calçamento
1. Forte do Morro     fort     1698  visit   50 min  leg      0 m
   El fuerte del cerro vigilaba el cruce del río; cada calle posterior del pueblo aún se curva hacia su puerta.
2. Largo da Matriz    square   1712  visit   25 min  leg    261 m
8. Teatro da Vila     theatre  1897  visit   45 min  leg    146 m
8 stops · 199 years (1698–1897) · walk 1257 m (17 min) · visit 260 min · total 277 min · half_day
```

## Entrada de ejemplo

Consulta [`exemplo/cidade.json`](exemplo/cidade.json) — pueblo ficticio con datos fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada parada tiene `name`, `type`, `year`, `x_m`/`y_m` en una cuadrícula local en metros, `visit_min` y, opcionalmente, `story` o `story_en`/`story_pt`/`story_es`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1386","porta":13860}` |
| GET | `/api/demo` | ruta de la demo determinista |
| POST | `/api/roteiro` | crea la ruta desde `{"city":"...","order":"chrono","stops":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Las historias y coordenadas son las que aportas; el pueblo de la demo, Vila do Calçamento, es ficticio y su cuadrícula es ilustrativa. Las distancias son líneas rectas entre paradas, no navegación calle a calle. Comprueba horarios, accesibilidad y seguridad en el lugar: esto **no** sustituye a los organismos oficiales de patrimonio, los mapas ni los guías locales.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
