# Floyd-Warshall Algorithm

## Overview
Floyd-Warshall is a **Dynamic Programming-based All-Pairs Shortest Path (APSP)** algorithm used to calculate the shortest distances between every pair of vertices in a weighted graph.

It supports positive, zero and negative edge weights and can detect negative-weight cycles.

## Working Principle
The algorithm considers every vertex as a possible intermediate vertex between a source `i` and destination `j`.

It compares:
1. Direct distance from `i` to `j`.
2. Distance from `i` to `k` plus distance from `k` to `j`.

**DP Transition:**

`D[i][j] = min(D[i][j], D[i][k] + D[k][j])`

### Algorithm Steps
1. Initialize a V × V distance matrix with infinity.
2. Set diagonal elements to zero.
3. Store the weights of directly connected vertices.
4. Consider every vertex `k` as an intermediate vertex.
5. Update distances between every pair `(i, j)` using the DP transition.
6. After all iterations, the matrix contains the shortest distances between all vertex pairs, provided no negative cycle exists.

## Negative-Weight Edges and Cycles
- Supports negative edge weights, unlike Dijkstra's algorithm.
- A negative-weight cycle is a cycle whose total edge weight is negative.
- Repeated traversal of such a cycle keeps decreasing the path cost, making a finite shortest distance undefined for affected vertex pairs.
- Negative cycles can be detected if any diagonal element becomes negative after execution: `D[i][i] < 0`.

**Note:** The current implementation does not explicitly perform negative-cycle detection.

## Complexity Analysis

| Operation | Complexity |
|---|---|
| Graph initialization | O(V²) |
| Floyd-Warshall | O(V³) |
| Overall time | **O(V³)** |
| Space | **O(V²)** |

## Graph Representation
Uses an **Adjacency Matrix**:
- `graph[i][j]` stores the edge weight.
- `float('inf')` represents the absence of a direct edge.
- Diagonal elements are initialized to zero.

## Applications
- Network routing and optimization.
- Finding shortest distances between all cities.
- All-pairs shortest-path problems.
- Negative-weight cycle detection.

## Conclusion
Floyd-Warshall provides an efficient and straightforward DP-based solution for all-pairs shortest paths. Its O(V³) time complexity makes it particularly suitable for relatively small or dense graphs.
