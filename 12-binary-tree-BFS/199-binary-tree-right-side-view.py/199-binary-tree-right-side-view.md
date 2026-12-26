
# 199. Binary Tree Right Side View
Difficulty:Medium
topic:binary tree-BFs

## Description

I used a queue to visit the tree level by level. First, I checked if the root was empty and returned an empty list if it was.

I added the root node to the queue and created an empty result list. For each level, I counted the number of nodes before processing them. I removed each node from the front of the queue and added its left and right children if they existed.

I used the index of the current node to check whether it was the last node at that level. If it was, I added its value to the result list. Finally, I returned the result after visiting all levels.

## Example

Input: root = [1,2,3,null,5,null,4]

Output: [1,3,4]

The rightmost nodes at each level are 1, 3, and 4.

## Analysis

Time Complexity:

- Checking if the root is empty takes O(1).
- Adding the root to the queue takes O(1).
- Counting the nodes at each level takes O(1) per level.
- Removing a node using pop(0) takes O(n square) in the worst case because the remaining elements must shift.
- Adding left and right children takes O(1) per insertion.
- Checking the last node of each level takes O(1) per node.
- Appending the visible node to the result takes O(1) per level.

Total Time Complexity: O(n²) because removing elements from the front of a Python list can require shifting the remaining elements.

The main reason the time complexity becomes O(n²) is the use of pop(0) when removing nodes from the queue.

In Python, pop(0) removes the first element, but all the remaining elements must shift one position to the left.

For example, if the queue contains 4 elements:

- First pop: 3 elements shift.
- Second pop: 2 elements shift.
- Third pop: 1 element shifts.
- Fourth pop: 0 elements shift.

Total shifting operations:

3 + 2 + 1 + 0 = 6

For n elements, the total shifting operations are:

(n-1) + (n-2) + ... + 1 + 0

This gives:

n(n-1)/2

After simplifying and ignoring constants and lower-order terms, we get O(n²).

The other operations, such as checking children and adding nodes to the queue, take O(n) in total.

Therefore, the total time complexity is O(n²) because of the repeated shifting caused by pop(0).


Space Complexity: O(n) for the queue and result list in the worst case.

## Edge Cases

- Empty tree: Return an empty list.
- Tree with only one node: Return the root value.
- Tree with only left children: Return the last node at each level.
- Tree with only right children: Return the rightmost node at each level.
- Tree with both left and right children: Return the last node at every level.
