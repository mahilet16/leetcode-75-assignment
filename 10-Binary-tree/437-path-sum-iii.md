# 437. Path Sum III

Difficulty: Medium

Topic: Binary Tree

## 1. Description

Given the root of a binary tree and an integer `targetSum`, return the number of paths where the sum of the node values equals `targetSum`. A path can start and end at any nodes but must move from parent to child.

## 2. Example

**Input:**

```text
        10
       /  \
      5   -3
     / \    \
    3   2    11
   / \   \
  3  -2   1
```

Target Sum = 8

**Output:** 3

**Explanation:** The valid paths are:

- 5 → 3
- 5 → 2 → 1
- -3 → 11

## 3. Analysis

Use two recursive functions. `count_from_node()` counts valid paths starting from the current node, while `pathSum()` visits every node and starts a new path search. The running sum is updated as we move down the tree, and the returned counts are added together.

### Complexity Analysis

**Time Complexity: O(n²) worst case**

- Function definition: O(1).
- Check whether node is None: O(1) per call.
- Add node value to current sum: O(1) per call.
- Compare current sum with target: O(1) per call.
- Update count: O(1) per call.
- Recursive left and right calls: O(n) for each complete traversal from a starting node.
- Outer recursive calls start a new traversal from every node.
- In a skewed tree, total visits are n + (n-1) + ... + 1.

Total: O(n²) worst case.

**Space Complexity: O(h)**

- Recursive call stack: O(h), where h is the height of the tree.
- No additional data structures are used.

Total: O(h), worst case O(n).

## 4. Edge Cases

- Empty tree.
- Single node equal to target.
- Single node not equal to target.
- Negative node values.
- Multiple paths with the same target sum.