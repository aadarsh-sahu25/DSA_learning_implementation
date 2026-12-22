# Topological Sort (DFS)

## Overview
Topological sorting is a linear ordering of vertices in a **Directed Acyclic Graph (DAG)** such that for every directed edge `u → v`, vertex `u` appears before vertex `v`.

It is applicable only to directed graphs without cycles.

## Implementation
This implementation uses **Depth First Search (DFS)** to perform topological sorting.

- Uses three colors to track vertex states:
  - `w` – White: Unvisited vertex.
  - `g` – Grey: Currently being visited.
  - `b` – Black: Fully processed vertex.
- Performs DFS on every unvisited vertex to handle disconnected components.
- A vertex is added to the topological order after all its adjacent vertices have been processed.
- Uses a shared mutable flag `possible = [1]` for cycle detection.
- If a back edge is detected (`color[v] == 'g'`), a cycle exists. The flag is set to `0`, and further DFS traversal is stopped.
- If no cycle is detected, the resulting list represents a valid topological ordering.

## Cycle Detection
A **back edge** is an edge from the current vertex to a grey vertex.

If such an edge is found, it indicates a cycle, making topological sorting impossible.

## Complexity Analysis

Let `V` be the number of vertices and `E` be the number of edges.

| Operation | Complexity |
|---|---|
| DFS traversal | O(V + E) |
| Topological ordering using `insert(0, i)` | O(V²) |
| Total time complexity | O(V² + E) |
| Auxiliary space | O(V) |
| Graph storage | O(V + E) |

## Applications
- Task scheduling and dependency resolution.
- Course prerequisite ordering.
- Build systems and package dependency management.
- Determining a valid execution order of dependent tasks.
