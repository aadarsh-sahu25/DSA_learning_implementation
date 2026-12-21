# Breadth-First Search (BFS)

## Overview
Breadth-First Search (BFS) is a graph traversal algorithm that explores vertices level by level, visiting all neighbouring vertices before moving to the next level. It is generally used for unweighted graphs and helps find the shortest path (minimum number of edges) between a source vertex and other reachable vertices.

## Implementation
- Reuses the adjacency-list implementation from a separate module.
- Uses a FIFO queue to maintain traversal order.
- Starts traversal from vertex `0`.
- Maintains a visited array to prevent revisiting vertices.
- Explores neighbouring vertices level by level.
- Supports directed and undirected graphs.
- Visits only vertices reachable from the source vertex.

## Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Graph construction | O(V + E) |
| Visited array initialization | O(V) |
| BFS traversal | O(V + E)* |
| Queue insertion | O(1) amortized |
| Queue deletion using `pop(0)` | O(V) worst case |
| Space complexity | O(V + E) |

*BFS traversal achieves O(V + E) when using an efficient queue such as `collections.deque`.

## Key Properties
- Performs level-order traversal.
- Uses FIFO queue ordering.
- Finds shortest paths in unweighted graphs.
- Does not necessarily find shortest paths in weighted graphs.
- Visits each reachable vertex and examines its adjacency entries.
