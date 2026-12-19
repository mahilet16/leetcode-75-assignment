# 872. Leaf-Similar Trees

Difficulty: Easy  
Topic: Binary Tree

## 1. Description

In this problem, we are given two binary trees, and we have to check whether their leaf nodes have the same values in the same left-to-right order.

- First, I created a helper function called `get_leaves` to collect the leaf nodes.
- I checked if the current node is `None`. If it is, I return.
- I checked whether both the left and right children are `None`. If they are, the node is a leaf, so I append its value to the list.
- If the node is not a leaf, I recursively visit its left and right children.
- I created two empty lists to store the leaves of the two trees separately.
- Finally, I compared the two lists and returned `True` if they are equal, otherwise `False`.

## 2. Example

Input:

Tree 1 leaf sequence: `[6,7,4,9,8]`

Tree 2 leaf sequence: `[6,7,4,8]`

Output: `False`

Explanation: The two trees have different leaf sequences because the first tree contains an additional leaf with value `9`.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Checking if a node is `None`: O(1) per call.
- Checking whether a node is a leaf: O(1) per node.
- The recursive function visits every node in both trees once: O(n).
- Appending leaf values takes O(n) total in the worst case.
- Comparing the two leaf lists takes O(n) in the worst case.

Therefore: O(n) + O(n) = **O(n)**.

**Space Complexity: O(n)**

- The two lists store the leaf values. In the worst case, they can contain n values.
- Recursive calls use O(h) stack space, where h is the maximum tree height.

Therefore: **O(n)** auxiliary space.

## 4. Edge Cases

1. Both trees are empty.
2. Both trees contain only one node.
3. Trees have different numbers of leaves.
4. Trees have the same leaf values but in a different order.
5. Trees have different structures but the same leaf sequence.