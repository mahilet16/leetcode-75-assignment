# 437. Path Sum III

Difficulty: Medium

Topic: Binary Tree 

## 1. Description

- The goal is to count the number of paths in a binary tree whose sum equals the given `targetSum`.
- A path must move from parent to child, but it does not have to start at the root or end at a leaf.
- I used DFS with prefix sum and a dictionary to keep track of previous sums.
- For each node, I calculate the current path sum and check whether `current_sum - targetSum` exists in the dictionary.
- I increase the count when a matching previous sum is found.
- I use backtracking to remove the current prefix sum when returning from a branch.

## 2. Example

**Input:**


        10
       /  \
      5   -3
     / \    \
    3   2    11
   / \   \
  3  -2   1


Target Sum = 8

**Output:**


3


**Explanation:**

There are three valid paths:

- 5 → 3 = 8
- 5 → 2 → 1 = 8
- -3 → 11 = 8

## 3. Analysis

- Initialize a dictionary with `{0: 1}` to account for paths starting at the root.
- Use DFS to visit each node and calculate the running sum.
- Check whether `current_sum - targetSum` exists in the dictionary.
- Update the dictionary with the current prefix sum.
- Recursively explore the left and right children.
- Decrease the current prefix sum count when returning from a branch to prevent it from affecting other branches.
- Return the total number of valid paths.

### Complexity Analysis

**Time Complexity: O(n)**

- Initialize the dictionary: O(1).
- Visit each node once using DFS: O(n).
- Calculate the running sum at each node: O(1).
- Search the dictionary using `get()`: O(1) average.
- Update the dictionary: O(1) average.
- Explore the left and right children: O(n) total across the tree.
- Remove the current prefix sum when backtracking: O(1) per node.

Total: **O(n)**

**Space Complexity: O(n)**

- Prefix sum dictionary: O(n) in the worst case.
- Recursive DFS call stack: O(h), where h is the tree height.
- Total: **O(n)** in the worst case.

## 4. Edge Cases

- Empty tree: return 0.
- A single node equal to the target: return 1.
- A single node not equal to the target: return 0.
- Negative node values: prefix sums correctly handle negative numbers.
- Multiple paths with the same sum: count all valid paths.
- Paths starting below the root: they are counted using prefix sums.