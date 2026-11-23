# HackerRank Artificial Intelligence: Bot Building & Grid Search Algorithms in Python

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![HackerRank](https://img.shields.io/badge/HackerRank-AI%20Domain-brightgreen.svg)](https://www.hackerrank.com/domains/ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Soluciones optimizadas en Python para los desafíos clásicos del dominio de **Inteligencia Artificial (Subdominio: Bot Building)** de **HackerRank**. Los algoritmos implementan agentes inteligentes autónomos que perciben estados de un entorno matricial discretizado (*Grid World*), calculan métricas de distancia Manhattan y planifican secuencias de acciones óptimas para rescate y limpieza.

---

## 🤖 Algoritmos y Desafíos Resueltos

```mermaid
flowchart TD
    subgraph Env["Percepción del Entorno (Grid World N x N)"]
        G["Matriz de Celdas (Bot, Princesa, Suciedad)"]
    end
    subgraph Agents["Agentes Inteligentes Implementados"]
        A1["BotSavePrincess.py<br>(Ruta Completa Manhattan)"]
        A2["BotSavesPrincess2.py<br>(Planificación de Siguiente Movimiento)"]
        A3["BotClean.py<br>(Agente de Limpieza Reactivo)"]
    end
    G --> A1 & A2 & A3
    A1 --> R1["Secuencia de Comandos (UP/DOWN/LEFT/RIGHT)"]
    A2 --> R2["Siguiente Acción Óptima Inmediata"]
    A3 --> R3["Acciones de Traslación o CLEAN"]
```

---

### 1. Bot Building: Bot saves princess (`BotSavePrincess.py`)

- **Descripción**: La princesa `p` se encuentra atrapada en una de las cuatro esquinas de una cuadrícula cuadrada de dimensión impar $N \times N$, mientras que el bot `m` inicia en el centro exacto $\left( \frac{N-1}{2}, \frac{N-1}{2} \right)$.
- **Estrategia**: Detección de coordenadas cartesianas de ambos agentes y cálculo de la trayectoria óptima basada en la métrica de distancia de Manhattan:

$$d_M(m, p) = |r_m - r_p| + |c_m - c_p|$$

- **Salida**: Genera la secuencia exhaustiva de movimientos cardinales (`UP`, `DOWN`, `LEFT`, `RIGHT`) para alcanzar a la princesa en el número mínimo teórico de pasos.

---

### 2. Bot Building: Bot saves princess - 2 (`BotSavesPrincess2.py`)

- **Descripción**: Generalización del problema anterior en la cual la princesa `p` y el bot `m` pueden ocupar cualquier coordenada arbitraria dentro de la matriz.
- **Estrategia**: Función de decisión reactiva `nextMove(n, r, c, grid)` que evalúa el gradiente posicional y emite la acción unitaria inmediata que minimiza la distancia residual a la meta.

---

### 3. Bot Building: Bot Clean (`BotClean.py`)

- **Descripción**: Simulación de un agente aspirador inteligente en una cuadrícula de $5 \times 5$. El entorno contiene múltiples casillas con suciedad marcadas con el carácter `'d'`.
- **Estrategia**:
  1. Identifica la celda sucia más cercana al bot.
  2. Si el bot se encuentra sobre una celda sucia ($r_b = r_d \land c_b = c_d$), emite la acción `CLEAN`.
  3. Si el bot está distante, emite la acción cardinal de aproximación más directa.

---

## 📂 Estructura del Repositorio

```text
artificial-intelligence/
├── BotSavePrincess.py     # Rescate de princesa desde el centro con trayectoria completa
├── BotSavesPrincess2.py   # Decision reactiva paso a paso para rescate arbitrario
└── BotClean.py            # Agente reactivo de exploracion y limpieza de cuadricula
```

---

## 🚀 Requisitos y Ejecución

### Prerrequisitos

- **Python** (versión 3.6 o superior, sin dependencias externas requeridas).

### Ejecutar `BotSavePrincess.py`

```bash
python BotSavePrincess.py
```

**Ejemplo de Entrada (Consola):**
```text
3
---
-m-
p--
```

**Salida Resultante:**
```text
DOWN
LEFT
```

### Ejecutar `BotClean.py`

```bash
python BotClean.py
```

**Ejemplo de Entrada (Consola):**
```text
0 0
b---d
-d--d
--dd-
--d--
----d
```

**Salida Resultante:**
```text
RIGHT
```

---

## 📄 Licencia

Distribuido bajo la Licencia MIT. Consulta el archivo `LICENSE` para más información.
