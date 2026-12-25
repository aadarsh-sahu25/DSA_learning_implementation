# Minimum Spanning Tree (MST)

## What is a Minimum Spanning Tree?

A **Minimum Spanning Tree (MST)** is a spanning tree of a connected, weighted, undirected graph that connects all vertices with the minimum possible total edge weight.

A spanning tree must satisfy two important properties:

- It connects all `V` vertices of the graph.
- It contains exactly `V - 1` edges and has no cycles.

The objective of MST is to minimize the sum of the weights of all selected edges while maintaining connectivity.

### Algorithms Used for MST

Two commonly used algorithms to find a Minimum Spanning Tree are:

1. **Prim's Algorithm**
2. **Kruskal's Algorithm**

Both algorithms produce an MST for a connected, weighted, undirected graph, but follow different approaches.

---

## Prim's Algorithm

Prim's algorithm is a greedy algorithm that constructs an MST by starting from an arbitrary source vertex and gradually expanding the tree.

At every step, it selects the minimum-weight edge connecting a vertex already included in the MST to a vertex not yet included.

### Working of the Algorithm

1. Initialize a weight array with infinity for all vertices.
2. Initialize a parent array with `-1` to keep track of the MST structure.
3. Assign weight `0` to the source vertex.
4. Insert the source vertex into a min-priority queue.
5. Extract the vertex having the minimum weight.
6. Mark the extracted vertex as included in the MST.
7. Explore its adjacent vertices:
   - If an adjacent vertex is not yet included in the MST.
   - If the connecting edge has a smaller weight than its currently stored weight, update its weight and parent.
   - Insert the updated weight and vertex into the min-heap.
8. Repeat until the priority queue becomes empty.

The parent array represents the MST structure, while the weight array stores the minimum edge weight required to connect each vertex to the MST.

### Time Complexity of Prim's Algorithm

The time complexity depends on the data structure used to implement the priority queue.

| Implementation                   | Time Complexity  |
| -------------------------------- | ---------------- |
| Adjacency matrix / simple array  | O(V²)            |
| Binary min-heap + adjacency list | O((V + E) log V) |
| Fibonacci heap + adjacency list  | O(E + V log V)   |

Where:

- `V` = Number of vertices.
- `E` = Number of edges.

### Time Complexity of This Implementation

This implementation uses:

- **Adjacency List** for graph representation.
- **Binary Min-Heap** using Python's `heapq` module.
- **Weight Array** to maintain minimum connecting edge weights.
- **Parent Array** to maintain the MST structure.
- **MST Visited Array** to track vertices already included in the MST.

**Time Complexity:**

- Each vertex is finalized at most once.
- Every edge can cause a heap insertion when it improves the current best weight.
- Each heap insertion and extraction takes O(log V) time.

Therefore:

- Heap operations: O(log V)
- Adjacency list traversal: O(V + E)

**Overall Time Complexity: O((V + E) log V)**

For a connected graph, E ≥ V - 1, so this is commonly expressed as:

**O(E log V)**

**Space Complexity: O(V + E)**

This includes the adjacency list, priority queue, weight array, parent array, and MST visited array.

---

## Note

- Prim's algorithm grows the MST from a selected source vertex.
- Kruskal's algorithm sorts all edges by weight and selects the smallest edges while avoiding cycles, generally using a Disjoint Set Union (DSU).
- Both algorithms are greedy and produce a minimum spanning tree for a connected, weighted, undirected graph.
- If the graph is disconnected, Prim's algorithm starting from a single source only finds the minimum spanning tree of that source's connected component.
