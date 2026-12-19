# 450. Delete Node in a BST

Difficulty: Medium

Topic: Binary Search 

## 1. Description

The task was to delete a node with a given value from a Binary Search Tree and return the updated tree.

I solved it using recursion. First, I searched for the node by comparing the key with the current node's value. If the key was smaller, I moved left; if it was larger, I moved right.

When I found the node, I handled three situations:
- If it had no left child, I returned its right child.
- If it had no right child, I returned its left child.
- If it had two children, I found the smallest node in its right subtree (the inorder successor), replaced the current node's value with it, and then deleted the original successor.

I also assigned the returned recursive calls back to the left or right child to keep the updated tree connected.

## 2. Example

**Input:**

```text
        5
       / \
      3   6
     / \   \
    2   4   7

key = 3
```

**Output:**

```text
        5
       / \
      4   6
     /     \
    2       7
```

**Explanation:**

Node 3 had two children, so I replaced it with its inorder successor, 4, and then deleted the original node containing 4.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(h)**

- Checking whether the current node is None: O(1).
- Comparing the key with the current node: O(1).
- Moving to the left or right subtree: O(1) per call.
- Finding the inorder successor: O(h) in the worst case.
- Deleting the original successor: O(h) in the worst case.
- Each operation follows a path through the tree.

Total: O(h).

For a balanced BST: O(log n).

For a skewed BST: O(n).

**Space Complexity: O(h)**

- Recursive calls use the call stack.
- The maximum number of active calls depends on the tree height.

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