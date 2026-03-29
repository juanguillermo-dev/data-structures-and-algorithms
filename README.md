# Data Structures and Algorithms

Three progressive programming challenges implemented in Python using a custom data structures library (DISClib), developed for a Data Structures and Algorithms course. Each challenge applies a different family of algorithms to a real-world dataset.

## Overview

The projects use **DISClib**, a library that provides implementations of classic ADTs (Abstract Data Types) — lists, maps, priority queues, graphs, and ordered maps — along with sorting and graph algorithms. The dataset used is a large Spotify catalog (albums, artists, and tracks).

## Tech Stack

| | |
|---|---|
| Language | Python 3 |
| Data structures | DISClib (custom ADT library) |
| Dataset | Spotify (CSV — not included in repo) |
| Testing | unittest |

## Project Structure

```
data-structures-and-algorithms/
├── Reto-1/
│   └── Repositorio/Reto1-G6/
│       ├── App/                    # MVC application layer
│       │   ├── controller.py
│       │   ├── model.py
│       │   └── view.py
│       ├── DISClib/                # Data structures library
│       │   ├── ADT/                # Abstract interfaces (list, map, graph...)
│       │   ├── Algorithms/         # Sorting & graph algorithms
│       │   └── DataStructures/     # Concrete implementations
│       └── Test/                   # Unit tests by structure
├── Reto-2/
│   └── Repositorio/Reto2-Grupo21/
└── Reto-3/
    └── Repositorio/Reto3-Grupo21/
```

## Challenges

### Reto 1 — Sorting & Linear Structures
Implements and benchmarks sorting algorithms on Spotify data. Compares insertion sort, selection sort, shell sort, merge sort, and quicksort across different data sizes.

**Key structures:** ArrayList, SingleLinkedList, Stack, Queue

### Reto 2 — Maps & Ordered Maps
Solves query problems over the Spotify dataset using hash-based maps and ordered maps (BST / Red-Black Tree).

**Key structures:** ChainingHashTable, ProbeHashTable, BST, RBT

### Reto 3 — Graphs & Pathfinding
Models relationships in the dataset as a graph and applies traversal and shortest-path algorithms.

**Key structures:** AdjacencyList Graph  
**Algorithms:** BFS, DFS, Dijkstra, Prim, Bellman-Ford, SCC (Kosaraju)

## Algorithms Implemented

- **Sorting:** Insertion, Selection, Shell, Merge, Quick
- **Graph traversal:** BFS, DFS, DFO
- **Shortest path:** Dijkstra, Bellman-Ford
- **Minimum spanning tree:** Prim
- **Strongly connected components:** Kosaraju (SCC)

## Data

The Spotify CSV files used as input are not included in this repository due to their size. The dataset can be obtained from Kaggle. Place the files in the `Data/` folder of each reto before running.

## Running a Reto

```bash
cd Reto-1/Repositorio/Reto1-G6
python App/view.py
```

## Running Tests

```bash
cd Reto-1/Repositorio/Reto1-G6
python -m pytest Test/
```

## Course

Data Structures and Algorithms — Universidad de los Andes