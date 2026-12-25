
# Dijkstra's Shortest Path Algorithm

## What is Dijkstra's Algorithm?

Dijkstra's algorithm is a **greedy algorithm** used to find the shortest paths from a given source vertex to all other reachable vertices in a weighted graph.

It calculates the minimum total edge weight required to travel from the source vertex to every other vertex.

It works with **weighted graphs having non-negative edge weights** and can be implemented using an adjacency list and a priority queue.

---

## Dijkstra's Algorithm vs Minimum Spanning Tree (MST)

Although both algorithms use greedy approaches and weighted graphs, their objectives are different.

| Dijkstra's Algorithm | Minimum Spanning Tree |
|---|---|
| Finds shortest paths from a source vertex to all other vertices. | Connects all vertices with minimum total edge weight. |
| Minimizes the distance from the source to each vertex. | Minimizes the sum of selected edge weights. |
| Does not necessarily minimize the total weight of the selected parent edges. | Guarantees minimum total tree weight. |
| Produces a shortest-path tree. | Produces a minimum spanning tree. |

**Important distinction:**

An MST does not guarantee the shortest path between two vertices.

For example, consider a graph with three vertices:

- A -- B = 2
- B -- C = 2
- A -- C = 3

The MST selects A-B and B-C, giving a total cost of 4.

However, the shortest path from A to C is the direct edge A-C, with a cost of 3.

Thus, an MST minimizes the overall connection cost, whereas Dijkstra minimizes individual shortest-path distances from a source.

---

## Working of Dijkstra's Algorithm

Dijkstra's algorithm follows a greedy approach by repeatedly selecting the unvisited vertex having the smallest currently known distance from the source.

### Steps

1. Initialize a distance array with infinity for all vertices.
2. Initialize a parent array with `-1` to maintain the shortest-path structure.
3. Set the source vertex distance to `0`.
4. Insert the source vertex into a min-priority queue.
5. Extract the vertex having the minimum distance from the priority queue.
6. If the vertex has already been visited, skip it.
7. Otherwise, mark it as visited and explore its adjacent vertices.
8. For every unvisited neighbour:
   - Calculate the new distance using:

   `new_distance = distance[current] + edge_weight`

   - If the new distance is smaller than the currently stored distance, update the distance and parent arrays.
   - Insert the updated distance and neighbour into the min-heap.
9. Repeat until the priority queue becomes empty.

The final distance array stores the shortest distance from the source to every reachable vertex.

The parent array can be used to reconstruct the actual shortest path.

---

## Data Structures Used in This Implementation

- **Adjacency List:** Stores vertices and their corresponding edge weights.
- **Min-Heap:** Maintains vertices according to their currently known shortest distances.
- **Visited Array:** Ensures that each vertex is finalized only once.
- **Weight Array:** Stores the shortest known distance from the source.
- **Parent Array:** Maintains the predecessor of each vertex in the shortest-path tree.

Python's `heapq` module is used to implement the min-priority queue.

---

## Time Complexity

The time complexity depends on the graph representation and priority queue implementation.

| Implementation | Time Complexity |
|---|---|
| Adjacency matrix + simple array | O(V²) |
| Adjacency list + binary min-heap | O((V + E) log V) |
| Adjacency list + Fibonacci heap | O(E + V log V) |

Where:

- `V` = Number of vertices.
- `E` = Number of edges.

### Time Complexity of This Implementation

This implementation uses:

- Adjacency List for graph representation.
- Binary Min-Heap using Python's `heapq`.
- Visited, weight and parent arrays.

**Analysis:**

- Every vertex is finalized at most once.
- Every edge is examined at most once for an undirected graph (twice in the adjacency list representation).
- Each successful relaxation can result in a heap insertion.
- Each heap insertion and extraction takes O(log V) time.

Therefore:

- Heap operations: O((V + E) log V)
- Adjacency list traversal: O(V + E)

**Overall Time Complexity: O((V + E) log V)**

For a connected graph, this is commonly expressed as:

**O(E log V)**

**Space Complexity: O(V + E)**

This includes the adjacency list, priority queue, visited array, weight array and parent array.

---

## Important Notes

- Dijkstra's algorithm is a greedy shortest-path algorithm.
- It works only with non-negative edge weights.
- It can be used for both directed and undirected weighted graphs.
- It does not work correctly with negative edge weights; Bellman-Ford is an alternative when negative weights are present.
- Unreachable vertices retain an infinite distance and their parent remains `-1`.
- The parent array allows reconstruction of the shortest path between the source and any reachable destination.
