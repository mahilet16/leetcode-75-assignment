# 450. Delete Node in a BST

Difficulty: Medium

Topic: Binary Search Tree / Recursion

## 1. Description

The task was to delete a node with a given value from a Binary Search Tree and return the updated tree.

I solved it using recursion.

- I compared the key with the current node to decide whether to search left or right.
- If the node had no left child, I returned its right child.
- If the node had no right child, I returned its left child.
- If the node had two children, I found the smallest node in its right subtree and used it as the inorder successor.
- I replaced the current node's value with the successor's value.
- Finally, I deleted the original successor and reconnected the updated subtree.

## 2. Example

Input:

Tree: 5, 3, 6, 2, 4, 7

Key: 3

Output:

Tree: 5, 4, 6, 2, 7

Explanation:

- Node 3 had two children.
- Its inorder successor was 4.
- I replaced 3 with 4 and deleted the original node containing 4.

## 3. Analysis

### Complexity Analysis

Time Complexity: O(h)

- Checking whether the current node is None: O(1).
- Comparing the key with the current node: O(1).
- Moving to the left or right subtree: O(1) per call.
- Finding the inorder successor: O(h).
- Deleting the original successor: O(h).
- Each operation follows a path through the tree.

Total: O(h).

- Balanced BST: O(log n).
- Skewed BST: O(n).

Space Complexity: O(h)

- Recursive calls use the call stack.
- The maximum number of active calls depends on the height of the tree.

Total: O(h).

## 4. Edge Cases

- Empty tree.
- Deleting the root node.
- Key does not exist in the tree.
- Node has no children.
- Node has only a left child.
- Node has only a right child.
- Node has two children.
- Tree contains only one node.