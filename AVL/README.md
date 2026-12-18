# AVL Tree Implementation in Python

## 1. Introduction

An **AVL Tree (Adelson-Velsky and Landis Tree)** is a self-balancing Binary Search Tree (BST) that maintains logarithmic height through rotations after insertion and deletion.

## 2. Properties of AVL Tree

- Follows the Binary Search Tree property:
  - Left subtree contains smaller values.
  - Right subtree contains greater values.
- It is height-balanced.
- For every node, the height difference between its left and right subtrees must not exceed 1.

### Balance Factor (BF)

`BF = Height(Left Subtree) - Height(Right Subtree)`

Valid balance factors: **-1, 0, +1**.

- Height of NULL node = 0
- Height of leaf node = 1
- Height of node = `1 + max(left_height, right_height)`

## 3. AVL Rotations

Four rotations are used to restore balance:

| Case | Rotation |
|---|---|
| LL | Right Rotation |
| RR | Left Rotation |
| LR | Left Rotation + Right Rotation |
| RL | Right Rotation + Left Rotation |

## 4. Implementation

Implemented using Python classes with the following operations:

- `insertion()` – BST insertion with AVL balancing.
- `deletion()` – BST deletion using inorder successor and AVL rebalancing.
- `height()` – Calculates node height using stored height values.
- `balanc_fac()` – Calculates balance factor.
- `leftRotn()` – Performs left rotation.
- `rightRotn()` – Performs right rotation.
- `successor()` – Finds the inorder successor.
- `inorder()`, `preorder()`, `postorder()` – Tree traversal methods.

Duplicate values are not allowed.

## 5. Time Complexity

Let `n` be the number of nodes.

| Operation | Time Complexity |
|---|---|
| Search | O(log n) |
| Insertion | O(log n) |
| Deletion | O(log n) |
| Inorder Successor | O(log n) |
| Height Calculation | O(1) |
| Balance Factor | O(1) |
| Left/Right Rotation | O(1) |
| Tree Traversals | O(n) |

**Space Complexity:**
- Tree storage: O(n)
- Recursive operations: O(log n) auxiliary stack space.

## 6. Conclusion

This implementation demonstrates a self-balancing BST using height management, balance factor calculation, four types of rotations, insertion, deletion and tree traversals.

AVL trees guarantee O(log n) time complexity for searching, insertion and deletion.

**Language:** Python 3  
**Concepts:** BST, AVL Balancing, Rotations, Recursion, Tree Traversals
