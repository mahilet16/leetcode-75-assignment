# 700. Search in a Binary Search Tree

Difficulty: Easy

Topic: Binary Search 

## 1. Description

The task was to find a given value in a Binary Search Tree and return the node containing that value with its subtree. If the value was not found, I returned `None`.

I solved it using recursion. I first checked if the current node was empty. Then I compared the target value with the current node's value. If they were equal, I returned the current node. If the target was smaller, I searched the left subtree; otherwise, I searched the right subtree.

## 2. Example

**Input:**
```python
root = [4, 2, 7, 1, 3]
val = 2
```

**Output:**
```text
    2
   / \
  1   3
```

**Explanation:**

The search started at node 4. Since 2 was smaller than 4, I moved left and found node 2. I returned that node with its children.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(h)**

- Checking if the current node is None: O(1).
- Comparing the target with the current node: O(1).
- Moving to the left or right child: O(1).
- Each recursive call visits only one child.
- At most h nodes are visited.

Total: O(h).

For a balanced BST: O(log n).

For a skewed BST: O(n).

**Space Complexity: O(h)**

- Recursive calls use the call stack.
- The maximum number of active calls depends on the height of the tree.

Total: O(h).

## 4. Edge Cases

- Empty tree.
- Target value is at the root.
- Target value is in the left subtree.
- Target value is in the right subtree.
- Target value does not exist in the tree.