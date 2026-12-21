# Graph Representation Using Adjacency List

## Overview
Implemented graph representation using an adjacency list in Python, where each vertex maintains a list of its adjacent vertices.

## Implementation
- Initializes an empty list for every vertex.
- Stores neighbouring vertices in their respective adjacency lists.
- Supports both directed and undirected graphs.
- Prevents duplicate edge insertion.
- Validates vertex indices before inserting edges.
- Displays the adjacency list of each vertex.

## Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Adjacency list initialization | O(V) |
| Edge insertion | O(V) worst case |
| Duplicate edge checking | O(V) worst case |
| Display graph | O(V + E) |
| Space complexity | O(V + E) |

## Key Properties
- Space-efficient for sparse graphs.
- Neighbour traversal takes O(degree(V)) time.
- Undirected graphs store each edge in both vertices' adjacency lists.
- Directed graphs store edges only in the source vertex's adjacency list.
- Supports self-loops.
