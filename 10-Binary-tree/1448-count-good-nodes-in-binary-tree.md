# 1448. Count Good Nodes in Binary Tree

Difficulty: Medium  
Topic: Binary Tree / DFS / Recursion

## 1. Description

In this problem, we are given a binary tree, and we have to count how many good nodes it contains.

A node is called good if its value is greater than or equal to every node value on the path from the root to that node.

- First, I created a recursive helper function called `theGood` that takes the current node and the maximum value encountered so far.
- If the node is `None`, I return 0 because there is no node to count.
- I compare the current node's value with the maximum value on its path.
- If the current value is greater than or equal to the maximum, I set `good = 1`; otherwise, I set it to `0`.
- I update the maximum using `max()` so that the next nodes receive the largest value encountered so far.
- I recursively visit the left and right children and store their returned counts in `left` and `right`.
- Finally, I add `good`, `left`, and `right` to get the total number of good nodes.

## 2. Example

Input:

```text
       3
      / \
     1   4
    /   / \
   3   1   5
```

Output: `4`

Explanation:

- Node 3 (root) is good.
- Node 1 is not good because 3 is greater.
- The second node 3 is good because it equals the maximum value on its path.
- Node 4 is good because it is greater than 3.
- Node 1 under node 4 is not good.
- Node 5 is good because it is greater than the previous maximum.

Therefore, there are 4 good nodes.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Checking if the current node is `None`: O(1) per call.
- Comparing the current node with the maximum: O(1) per node.
- Updating the maximum using `max()`: O(1) per node.
- Visiting every node in the tree exactly once: O(n).
- Adding the good, left, and right counts: O(1) per node.

Therefore: O(n) + O(n) = **O(n)**.

**Space Complexity: O(h)**

- The recursive calls use O(h) space on the call stack, where h is the height of the tree.
- No additional lists or data structures are created.

Therefore: **O(h)** auxiliary space.

## 4. Edge Cases

1. An empty tree.
2. A tree containing only the root.
3. All nodes have the same value.
4. Nodes have values smaller than their ancestors.
5. A tree where every node is good.
6. A tree where only the root is good.