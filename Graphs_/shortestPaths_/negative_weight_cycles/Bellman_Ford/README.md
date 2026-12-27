# Bellman-Ford Algorithm

## Overview
The **Bellman-Ford algorithm** is a single-source shortest-path algorithm used to find the minimum distance from a given source vertex to all other vertices in a weighted directed graph.

Unlike Dijkstra's algorithm, Bellman-Ford supports **negative edge weights** and can detect negative-weight cycles reachable from the source vertex.

## Why Do We Need Bellman-Ford?

In weighted graphs, edges can represent costs, distances, time, or other quantities. Sometimes these weights can be negative.

For example:
- Financial transactions can represent profits and losses.
- Currency exchange rates can be transformed into edge weights for arbitrage detection.
- Certain network and optimization problems involve negative costs.

Dijkstra's algorithm does not correctly handle negative-weight edges in general because it assumes that once a vertex is finalized with its minimum distance, that distance will not improve later.

A negative edge can violate this assumption by providing a shorter path to an already processed vertex.

Therefore, Bellman-Ford is useful when negative edge weights are present.

## Negative-Weight Cycle

A negative-weight cycle is a cycle in a graph whose total edge weight is negative.

For example:

`A → B → C → A`

If the edge weights are:
- A → B = 2
- B → C = -5
- C → A = 1

Total cycle weight:

`2 + (-5) + 1 = -2`

Since the total weight is negative, repeatedly traversing this cycle keeps decreasing the path cost.

Consequently, there is no finite shortest-path distance for vertices reachable through this cycle.

Bellman-Ford detects such cycles if they are reachable from the selected source vertex.

## Working Principle

Bellman-Ford uses an operation called **Edge Relaxation**.

Relaxation means checking whether reaching a vertex through another vertex provides a shorter path.

For an edge `(u, v)` with weight `w`:

`if distance[u] + w < distance[v]:`

`    distance[v] = distance[u] + w`

### Algorithm Steps

1. Initialize the distance of every vertex to infinity.
2. Set the source vertex distance to zero.
3. Relax every edge in the graph repeatedly for `V - 1` iterations, where `V` represents the number of vertices.
4. Perform one additional iteration over all edges.
5. If any distance can still be reduced, a negative-weight cycle reachable from the source exists.
6. Otherwise, return the shortest distances from the source to all vertices.

### Why V - 1 Iterations?

In a graph containing `V` vertices, a shortest simple path can contain at most `V - 1` edges.

Each iteration relaxes all edges, allowing shortest-path distances to propagate through the graph.

After `V - 1` iterations, all shortest distances are determined, provided no reachable negative-weight cycle exists.

## Negative-Weight Cycle Detection

After completing `V - 1` iterations, Bellman-Ford checks all edges once again.

If an edge can still be relaxed, it indicates that a reachable negative-weight cycle exists.

This additional iteration is essential because distances should no longer decrease after the shortest paths have been calculated.

**Important:** An unreachable negative-weight cycle does not affect shortest paths from the selected source and is not reported by this implementation.

## Time Complexity

Let:
- `V` = Number of vertices
- `E` = Number of edges

| Operation | Time Complexity |
|---|---|
| Distance initialization | O(V) |
| Edge relaxation | O(V × E) |
| Negative cycle detection | O(E) |
| Overall | **O(V × E)** |

### Space Complexity

**O(V + E)**

The implementation maintains:
- An adjacency list: O(V + E)
- An edge list: O(E)
- A distance list: O(V)

## Implementation Details

This implementation uses:
- Adjacency List for weighted graph representation.
- Edge List for efficient traversal of all edges during relaxation.
- Distance List to maintain minimum distances from the source.
- An additional edge traversal to detect negative-weight cycles.
- A reachability check to avoid relaxing edges from unreachable vertices.

## Applications

- Shortest-path problems involving negative edge weights.
- Currency exchange arbitrage detection.
- Network routing and cost optimization.
- Graph-based optimization problems.
- Detecting negative-weight cycles in directed graphs.

## Conclusion

Bellman-Ford is an important shortest-path algorithm that extends the capabilities of Dijkstra's algorithm by supporting negative edge weights and detecting reachable negative-weight cycles.

Although it has a higher time complexity of O(V × E), it is useful in graph problems where negative edge weights make Dijkstra's algorithm unsuitable.
