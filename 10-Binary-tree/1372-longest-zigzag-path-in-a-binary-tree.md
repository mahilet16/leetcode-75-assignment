# 1372. Longest ZigZag Path in a Binary Tree

Difficulty: Medium

Topic: Binary Tree 

## 1. Description

The task was to find the longest ZigZag path in a binary tree. A ZigZag path means moving left and right alternately. The length is counted by the number of edges.

I solved it using recursion and tracked the current node, previous direction, and path length.

- I started from the root with a length of 0.
- If I continued in the opposite direction, I increased the length by 1.
- If I changed direction, I started a new path with a length of 1.
- I updated the maximum whenever I found a longer path.
- I used self.maximum to store the longest path.

## 2. Example

Input:

Tree: 1, 2, 3, 4, 5, 6, 8

Output: 4

Explanation:

- The path was 1 → 2 → 4 → 6 → 8.
- The directions were left, right, left, right.
- The path contained 4 edges.

## 3. Analysis

### Complexity Analysis

Time Complexity: O(n)

- Each node is visited once.
- Each node performs a constant number of operations.
- Each operation takes O(1).

Total: O(n).

Space Complexity: O(h)

- Recursive calls use the call stack.
- The maximum number of active calls depends on the height of the tree.

Total: O(h).

- Balanced tree: O(log n).
- Skewed tree: O(n).

## 4. Edge Cases

- Empty tree.
- Tree with only one node.
- Tree with only left children.
- Tree with only right children.
- Tree with alternating left and right children.
- Longest ZigZag path starts from a node other than the root.