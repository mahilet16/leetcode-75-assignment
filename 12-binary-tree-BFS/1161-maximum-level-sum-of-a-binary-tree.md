
# 1161. Maximum Level Sum of a Binary Tree

Difficulty: Medium

Topic: Binary TreeBFS

## Description

I solved this problem using a queue to visit the tree level by level. First, I checked if the root was empty. If it was, I returned 0.

I added the root node to the queue and used a variable to keep track of the maximum level sum. I also created a variable to store the level number.

For each level, I counted the nodes currently in the queue and initialized the total sum to 0. I removed each node from the front of the queue, added its value to the total, and added its left and right children to the queue if they existed.

After processing all the nodes at a level, I compared its sum with the maximum sum. If the current sum was greater, I updated the maximum sum and saved that level number.

Finally, I returned the level number with the highest sum.

## Example

Input: root = [1,7,0,7,-8]

Output: 2

The level sums are:

- Level 1: 1
- Level 2: 7 + 0 = 7
- Level 3: 7 + (-8) = -1

Level 2 has the maximum sum, so the answer is 2.

## Analysis

Time Complexity:

- Checking whether the root is empty takes O(1).
- Adding the root to the queue takes O(1).
- Counting the nodes at each level takes O(1) per level.
- Removing nodes using pop(0) takes O(n) in the worst case per removal.
- Adding the children to the queue takes O(1) per insertion.
- Calculating the level sum takes O(1) per node.
- Comparing the sums and updating the answer takes O(1) per level.

Total Time Complexity: O(n²) because pop(0) may shift the remaining queue elements each time a node is removed.

Space Complexity: O(n) for the queue in the worst case.

## Edge Cases

- Empty tree: Return 0.
- Tree with only one node: Return level 1.
- Tree with negative values: Compare the actual sums, even when they are negative.
- Tree with equal level sums: Return the smallest level number.
- Tree with multiple levels: Return the level with the greatest sum.
