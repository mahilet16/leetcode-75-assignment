# LeetCode 215 – Kth Largest Element in an Array

Difficulty: Medium

Topic: Heap / Priority Queue

## Description

I use the sort method to arrange the numbers in descending order, from largest to smallest. Then I access the element at index k-1 and return it. I use k-1 because Python list indexing starts from zero, so the kth largest element is found at index k-1.

## Example

Input: nums = [3, 2, 1, 5, 6, 4], k = 2

Output: 5

Explanation:

After sorting the array in descending order, it becomes [6, 5, 4, 3, 2, 1].

Since k = 2, I return the element at index 1, which is 5.

## Analysis

1. Sorting the array using sort(reverse=True) takes O(n log n) time.

2. Accessing nums[k-1] takes O(1) time.

3. Returning the selected element takes O(1) time.

Total Time Complexity: O(n log n), because sorting is the most expensive operation.

Space Complexity: O(n) auxiliary space in the worst case due to Python's sorting implementation.

## Edge Cases

1. nums = [1], k = 1 – Returns 1 because there is only one element.

2. nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4 – Returns 4 because it is the fourth largest element.

3. nums = [7, 7, 7, 7], k = 2 – Returns 7 because duplicate values count as separate positions.