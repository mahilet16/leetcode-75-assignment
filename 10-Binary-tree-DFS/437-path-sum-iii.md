# 437. Path Sum III

Difficulty: Medium

Topic: Binary Tree 

## 1. Description

Given the root of a binary tree and a target sum, count the number of paths whose node values add up to the target. A path can start at any node and must move downward from parent to child.

I solved this using two recursive functions:
- `count_from_node()` starts from a given node and calculates the sums of all downward paths starting there.
- `pathSum()` visits every node and calls the helper function to check paths starting from that node.
- The counts returned by the current node, left subtree, and right subtree are added to get the final result.

## 2. Example

**Input:**

```text id="twyyww"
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

**Explanation:**

The valid paths are:
- 5 → 3 = 8
- 5 → 2 → 1 = 8
- -3 → 11 = 8

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n²) worst case**

- Function definition: O(1).
- Check whether node is None: O(1) per call.
- Add node value to current sum: O(1) per call.
- Compare current sum with target: O(1) per call.
- Update count: O(1) per call.
- Recursive left and right calls: together explore all descendants of the starting node.
- The outer function starts a new path search from every node.
- In a skewed tree, the total visits are n + (n-1) + ... + 1.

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