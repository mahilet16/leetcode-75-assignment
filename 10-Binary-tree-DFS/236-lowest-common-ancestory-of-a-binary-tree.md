# 236. Lowest Common Ancestor of a Binary Tree

Difficulty: Medium

Topic: Binary Tree 

## 1. Description

The task was to find the lowest common ancestor of two given nodes in a binary tree.

I solved it using recursion.

- I first checked whether the current node was empty. If it was, I returned None.
- I checked whether the current node was equal to p or q. If it was, I returned that node.
- I searched the left and right subtrees recursively.
- If both sides returned a node, I returned the current node because p and q were found on different sides.
- If only one side returned a node, I returned that result.
- If neither side returned a node, I returned None.

## 2. Example

Input:

Tree: 3, 5, 1, 6, 2, 0, 8, 7, 4

p = 5

q = 4

Output: 5

Explanation:

- Node 5 is one of the given nodes.
- Node 4 is inside the subtree of node 5.
- Therefore, node 5 is the lowest common ancestor.

## 3. Analysis

### Complexity Analysis

Time Complexity: O(n)

- Checking whether the current node is None: O(1).
- Comparing the current node with p and q: O(1).
- Searching the left and right subtrees visits each node at most once.
- Each node performs a constant number of operations.

Total: O(n).

Space Complexity: O(h)

- Recursive calls use the call stack.
- The maximum number of active calls depends on the height of the tree.

Total: O(h).

- Balanced tree: O(log n).
- Skewed tree: O(n).

## 4. Edge Cases

- Empty tree.
- p and q are the same node.
- One node is an ancestor of the other.
- p and q are in different subtrees.
- One of the given nodes is the root.
- Both nodes are direct children of the same node.