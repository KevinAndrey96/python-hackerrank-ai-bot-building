# Agentes para los retos Bot Building de HackerRank en Python

[![CI](https://github.com/KevinAndrey96/python-hackerrank-ai-bot-building/actions/workflows/ci.yml/badge.svg)](https://github.com/KevinAndrey96/python-hackerrank-ai-bot-building/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-3776AB)
![Cobertura](https://img.shields.io/badge/cobertura-100%25-brightgreen)
![mypy](https://img.shields.io/badge/mypy-strict-2A6DB2)
[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-yellow.svg)](LICENSE)

Soluciones tipadas y probadas a los retos de **Inteligencia Artificial, subdominio Bot Building** de HackerRank. Cada agente percibe un tablero en cuadrícula, decide con distancia Manhattan y responde en el formato exacto del juez:

| Reto | Qué decide el agente |
| :--- | :--- |
| [Bot saves princess](https://www.hackerrank.com/challenges/saveprincess) | La ruta completa desde el centro del tablero hasta la princesa en una esquina. |
| [Bot saves princess 2](https://www.hackerrank.com/challenges/saveprincess2) | Solo el siguiente paso, desde cualquier casilla. |
| [BotClean](https://www.hackerrank.com/challenges/botclean) | El siguiente paso para limpiar un tablero de 5 x 5. |
| [BotClean Large](https://www.hackerrank.com/challenges/botcleanlarge) | Lo mismo en tableros rectangulares de cualquier tamaño. |

## Contenido

- [Cómo decide cada agente](#cómo-decide-cada-agente)
- [Uso](#uso)
- [Arquitectura](#arquitectura)
- [Pruebas y calidad](#pruebas-y-calidad)
- [Historia del proyecto](#historia-del-proyecto)

## Cómo decide cada agente

En una cuadrícula con movimientos ortogonales de costo uno, la distancia más corta entre dos casillas es la distancia Manhattan

$$
d\big((r_1, c_1), (r_2, c_2)\big) = |r_1 - r_2| + |c_1 - c_2|.
$$

**Rescate de la princesa.** Cualquier secuencia con $|r_1 - r_2|$ pasos verticales y $|c_1 - c_2|$ horizontales en la dirección correcta es óptima. El agente cierra primero la distancia en filas y luego en columnas; en la parte 2, cada turno da un paso que reduce la distancia en exactamente uno.

**Limpieza.** En cada turno el bot limpia si está sobre una casilla sucia; si no, se dirige a la casilla sucia más cercana por distancia Manhattan, desempatando en orden de filas para que la política sea determinista. Encontrar el orden óptimo de visita sería un problema del viajante; esta política voraz del vecino más cercano es la estándar para el reto y termina siempre: cada casilla sucia exige un `CLEAN` y, a lo sumo, $h + w - 2$ movimientos para llegar a ella.

El ejemplo del enunciado de BotClean, con 7 casillas sucias, se limpia en 22 turnos (15 movimientos y 7 limpiezas):

```text
b---d
-d--d
--dd-
--d--
----d
```

La versión original de 2020 elegía la primera casilla sucia de la primera fila en lugar de la más cercana, de modo que el bot podía cruzar el tablero dejando suciedad a su lado.

## Uso

Requiere Python 3.12 o superior y [uv](https://docs.astral.sh/uv/).

```bash
uv sync
printf '3\n---\n-m-\np--\n' | uv run bot-building save-princess
# DOWN
# LEFT

printf '0 0\nb---d\n-d--d\n--dd-\n--d--\n----d\n' | uv run bot-building bot-clean
# DOWN
```

Los retos disponibles son `save-princess`, `save-princess-2`, `bot-clean` y `bot-clean-large`; cada uno lee la entrada estándar en el formato del enunciado. Una entrada inválida termina con código 2 y un mensaje en la salida de error.

Como librería:

```python
from bot_building import Grid, Position, next_clean_move, path_to_princess, simulate_cleaning

grid = Grid.parse(["---", "-m-", "p--"])
path_to_princess(grid)            # [Move.DOWN, Move.LEFT]

tablero = Grid.parse(["b---d", "-d--d", "--dd-", "--d--", "----d"])
next_clean_move(tablero, Position(0, 0))      # Move.DOWN
simulate_cleaning(tablero, Position(0, 0))    # CleaningRun con los 22 turnos y el tablero final
```

## Arquitectura

```text
src/bot_building/
  grid.py            Position, Grid inmutable, Move y caminos Manhattan
  save_princess.py   Bot saves princess 1 y 2
  bot_clean.py       BotClean y BotClean Large, simulador de turnos
  cli.py             entrada estándar en el formato del juez
tests/               pytest e Hypothesis
```

El tablero es inmutable (`Grid.replaced` devuelve una copia), así que el simulador reproduce el juego turno a turno sin efectos laterales. Los errores de formato se reportan con `GridError`, una subclase de `ValueError`.

## Pruebas y calidad

```bash
uv run pytest --cov
uv run ruff check src tests && uv run ruff format --check src tests
uv run mypy
```

32 pruebas con cobertura del 100 % de líneas y ramas. Las pruebas basadas en propiedades con Hypothesis generan cientos de tableros aleatorios y verifican que los caminos tienen longitud Manhattan y llegan al destino, que cada paso de la parte 2 acerca al bot exactamente una casilla y que cualquier tablero rectangular queda limpio con una limpieza por casilla sucia y dentro de la cota de movimientos. El pipeline de GitHub Actions ejecuta Ruff y mypy en modo estricto, las pruebas en Python 3.12, 3.13 y 3.14, una prueba de humo del comando instalado y la construcción del paquete con `twine check`.

## Historia del proyecto

Las soluciones nacieron en agosto de 2020 como tres scripts sueltos para pegar en el editor de HackerRank. En 2026 se reescribieron como un paquete con tipos, un modelo de tablero compartido, la corrección de la política de limpieza, soporte para tableros rectangulares, una interfaz de línea de comandos y pruebas automatizadas. El código original se conserva en el tag [`v0.1-hackerrank-2020`](https://github.com/KevinAndrey96/python-hackerrank-ai-bot-building/tree/v0.1-hackerrank-2020).

## Autor

**Kevin Andrey Herrera Silva** · [GitHub](https://github.com/KevinAndrey96)

## Licencia

Distribuido bajo la [licencia MIT](LICENSE).
