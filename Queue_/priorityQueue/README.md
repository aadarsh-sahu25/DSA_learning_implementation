
# Max Heap (Priority Queue) ⚡

A **Max Heap** is a Complete Binary Tree that follows the Max Heap Property, where every parent node is greater than or equal to its children. The maximum element is always present at the root.

It is commonly used to implement a **Priority Queue**, where the element with the highest priority is extracted first.

## Operations

- **Build Max Heap:** Convert an unordered array into a Max Heap.
- **Insert (Enqueue):** Insert a new element while maintaining the Max Heap property.
- **Extract Maximum (Dequeue):** Remove and return the maximum element (root).
- **Peek Maximum:** Retrieve the maximum element without removing it.
- **Max Heapify:** Restore the Max Heap property from a given index.

## Implementation

- Implemented using Python Lists (Array Representation of Binary Heap).
- Heapify Up (Bubble Up) for insertion.
- Heapify Down (Bubble Down) for extraction.
- Bottom-up approach for building a Max Heap.

## Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Build Max Heap | O(n) | (bottom up approach)
| Insert | O(log n) |
| Extract Maximum | O(log n) |
| Peek Maximum | O(1) |
| Max Heapify | O(log n) |

## Future Implementation

- Min Heap-based Priority Queue.
- Heap Sort.

**Note:** Heap Sort will be implemented separately while going through the different sorting algorithms.
