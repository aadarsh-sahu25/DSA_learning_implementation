# Graph Representation Using Adjacency Matrix

## Overview
Implemented an undirected/directed graph representation using a 2D adjacency matrix in Python.

## Implementation
- Creates a `V × V` matrix initialized with 0.
- `matrix[i][j] = 1` indicates an edge between vertices `i` and `j`.
- `matrix[i][j] = 0` indicates no edge.
- Supports both directed and undirected graphs.
- Prevents duplicate edge insertion.
- Validates vertex indices before inserting edges.
- Displays the adjacency matrix.

## Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Matrix initialization | O(V²) |
| Edge insertion | O(1) |
| Duplicate edge checking | O(1) |
| Display matrix | O(V²) |
| Space complexity | O(V²) |

## Key Properties
- Suitable for dense graphs.
- Provides O(1) edge lookup.
- Undirected graphs have symmetric adjacency matrices.
- Directed graphs may have asymmetric adjacency matrices.
- Self-loops can be represented using diagonal entries.

**Note:** V = Number of vertices, E = Number of edges.
