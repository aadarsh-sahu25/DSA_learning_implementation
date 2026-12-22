
# Depth-First Search (DFS)

## Overview
Depth-First Search (DFS) is a graph traversal algorithm that explores a vertex as deeply as possible before backtracking. It uses recursion (or an explicit stack) to traverse graphs.

## Implementation
- Reuses the adjacency-list graph representation from a separate module.
- Uses recursive DFS traversal.
- Maintains a color array:
  - **White:** Unvisited vertex.
  - **Grey:** Currently being explored.
  - **Black:** Completely explored vertex.
- Records discovery and finishing times for every vertex.
- Stores the DFS traversal order in a separate list.
- Classifies directed graph edges into tree, back, forward, and cross edges.
- Handles disconnected graphs using a DFS forest.

## Edge Classification

For an edge `u → v`:

| Edge Type | Condition |
|---|---|
| Tree Edge | `color[v] == 'w'` |
| Back Edge | `color[v] == 'g'` |
| Forward Edge | `color[v] == 'b'` and `disc_time[v] > disc_time[u]` |
| Cross Edge | `color[v] == 'b'` and `disc_time[v] < disc_time[u]` |

## Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Initialize arrays | O(V) |
| DFS traversal | O(V + E) |
| Store traversal order | O(V) |
| Total auxiliary space | O(V) |
| Graph storage | O(V + E) |

## Key Properties
- Explores vertices depth-wise before backtracking.
- Uses recursion and a color-based mechanism to track visited vertices.
- Discovery time records when a vertex is first visited.
- Finishing time records when all adjacent vertices have been explored.
- Useful for cycle detection, topological sorting, connected components, and edge classification.

**Note:** This implementation uses a directed graph and classifies edges according to DFS colors and discovery timestamps.
