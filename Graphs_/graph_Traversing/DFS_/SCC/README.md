# Strongly Connected Components (SCC) — Kosaraju's Algorithm

## What is SCC?

A **Strongly Connected Component (SCC)** is a maximal set of vertices in a directed graph where every vertex is reachable from every other vertex in that set.

In simple words, for every pair of vertices `u` and `v` in an SCC:

- There must be a path from `u` to `v`.
- There must also be a path from `v` to `u`.

## Why do we need SCC?

SCCs help identify groups of vertices that are mutually reachable in a directed graph.

They are useful in:

- Detecting cycles and mutually dependent components.
- Analyzing dependencies between software modules.
- Network connectivity and web-page link analysis.
- Identifying strongly connected regions in directed networks.
- Simplifying complex directed graphs for further analysis.

## Connected Component vs Strongly Connected Component

A **connected component** is used for an undirected graph. Every vertex in the component is reachable from every other vertex.

An **SCC** is used for a directed graph. Every vertex must be reachable from every other vertex by following the edge directions.

## Real-World Application: Dependency Networks

Consider a directed graph representing dependencies between different states, regions, or systems.

- Each vertex represents a state or system.
- A directed edge `A → B` represents a dependency or connection from A to B.
- Some groups may have mutual dependencies, meaning every member can reach every other member.

These mutually reachable groups form SCCs.

For example, imagine a network of states where some states have circular dependency relationships. We can group each SCC into a single super-node.

### Condensation Graph

After identifying SCCs, we can combine all vertices belonging to the same SCC into one node. This produces a **condensation graph**.

An important property is that the condensation graph is always a **Directed Acyclic Graph (DAG)**.

This is useful because:

- We can apply topological sorting to determine a valid dependency-processing order.
- We can identify dependencies between different SCCs.
- We can simplify complex graphs before applying other graph algorithms.
- We can analyze the overall dependency structure without dealing with cycles inside individual SCCs.

**Note:** States are just an illustrative example of graph vertices; SCCs represent mutual reachability, not geographical connectivity.

## Kosaraju's Algorithm

Kosaraju's algorithm identifies all SCCs using two DFS traversals.

### Steps

**1. First DFS on the original graph**

- Perform DFS on all unvisited vertices.
- Store each vertex when its DFS call finishes.
- This produces the finishing-time order.

**2. Construct the transpose graph**

- Reverse the direction of every directed edge.
- For every edge `u → v`, add `v → u`.

**3. Reverse the finishing order**

- Process vertices in decreasing order of finishing time.

**4. Second DFS on the transpose graph**

- Perform DFS from each unvisited vertex in the reversed finishing order.
- All vertices visited in one DFS traversal form one SCC.

## What I implemented

- Adjacency-list representation of the directed graph.
- First DFS to calculate finishing order.
- Transpose graph construction by reversing all edges.
- Reversal of the finishing-order list.
- Second DFS to identify and print individual SCCs.
- A fresh color array for each DFS pass to track visited vertices.

## Complexity Analysis

Let:

- `V` = Number of vertices.
- `E` = Number of directed edges.

| Operation | Time Complexity |
|---|---|
| First DFS | O(V + E) |
| Transpose graph construction | O(V + E) |
| Reverse finishing order | O(V) |
| Second DFS | O(V + E) |
| **Total Time Complexity** | **O(V + E)** |

**Space Complexity:** O(V + E), including the original graph, transpose graph, color arrays, finishing-order list and DFS recursion stack.

Kosaraju's algorithm efficiently finds all strongly connected components in a directed graph in linear time.
