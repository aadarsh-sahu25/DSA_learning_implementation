
# Binary Search Tree (BST)

## 1. Theory

A **Binary Search Tree (BST)** is a hierarchical, node-based data structure in which each node contains data and references to at most two children: a left child and a right child.

A BST follows a specific ordering property that makes searching, insertion, and deletion efficient.

## 2. Properties of BST

- **Parent Node:** A node that has one or more child nodes.
- **Left Child:** A node whose value is smaller than its parent node.
- **Right Child:** A node whose value is greater than its parent node.
- **Child Node:** A node directly connected below another node.
- **Root Node:** The topmost node of the tree, which has no parent.
- **Leaf Node:** A node that has no children.
- **Subtree:** A smaller tree formed by a node and its descendants.

### BST Ordering Property

For every node in the tree:

- All values in its left subtree are smaller than the node's value.
- All values in its right subtree are greater than the node's value.
- Both left and right subtrees must independently satisfy the BST property.

**Note:** This implementation does not allow duplicate values.

## 3. Methods Implemented

### 1. Insertion
- Inserts a new node while maintaining the BST ordering property.
- Uses an iterative approach to locate the appropriate position.
- Duplicate values are ignored.

### 2. Deletion
- Removes a specified node while maintaining the BST property.
- Uses a recursive approach.
- Handles three cases:
  - **Leaf Node:** Removes the node by returning `None`.
  - **One Child:** Replaces the node with its existing child.
  - **Two Children:** Replaces the node's value with its inorder successor and recursively deletes the successor.

### 3. Inorder Successor
- Finds the smallest-valued node in the right subtree.
- Used during deletion when the target node has two children.
- Obtained by traversing towards the leftmost node of the right subtree.

### 4. Inorder Traversal
- Visits nodes in the order: Left → Root → Right.
- Produces elements in ascending order for a BST.

### 5. Preorder Traversal
- Visits nodes in the order: Root → Left → Right.

### 6. Postorder Traversal
- Visits nodes in the order: Left → Right → Root.

## 4. Time and Space Complexity

Let `n` represent the total number of nodes and `h` represent the height of the tree.

| Operation | Average Case | Worst Case |
|---|---:|---:|
| Insertion | O(log n) | O(n) |
| Deletion | O(log n) | O(n) |
| Inorder Successor | O(log n) | O(n) |
| Inorder Traversal | O(n) | O(n) |
| Preorder Traversal | O(n) | O(n) |
| Postorder Traversal | O(n) | O(n) |

### Space Complexity

- **Insertion:** O(1) auxiliary space (iterative).
- **Deletion:** O(h) recursive stack space.
- **Successor:** O(1) auxiliary space (iterative).
- **Tree Traversals:** O(h) recursive stack space.

## 5. Important Observation

The efficiency of a BST depends on its height.

- **Balanced BST:** Height is approximately O(log n), resulting in efficient operations.
- **Skewed BST:** Height can become O(n), causing operations to degrade to linear time.

A standard BST does not automatically maintain balance.
