# 104. Maximum Depth of Binary Tree

**Difficulty:** Easy  
**Topic:** Binary Tree

## 1. Description

Given the root of a binary tree, find its maximum depth. Maximum depth is the number of nodes along the longest path from the root node to the farthest leaf node.

## 2. Example

**Input:**
```text
       1
      / \
     2   3
    /
   4
```

**Output:**
```text
3
```

**Explanation:** The longest path is `1 → 2 → 4`, which contains 3 nodes.

## 3. Analysis

I used recursion to calculate the depth of the left and right subtrees.

- If the current node is `None`, return `0` because there is no node.
- Calculate the depth of the left subtree.
- Calculate the depth of the right subtree.
- Add `1` for the current node and return the greater depth.

### Complexity Analysis

**Time Complexity: O(n)**

- Each node is visited exactly once.
- Each visit performs constant-time operations.
- Therefore, the total time complexity is O(n), where n is the number of nodes.

**Space Complexity: O(h)**

- Recursive calls use the call stack.
- The maximum number of active calls depends on the height of the tree.
- Therefore, the auxiliary space complexity is O(h).

## 4. Edge Cases

- Empty tree: returns `0`.
- Tree with only one node: returns `1`.
- Tree with only left or right children: returns the number of nodes in that path.
