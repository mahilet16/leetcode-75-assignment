# LeetCode 2542 – Maximum Subsequence Score

Difficulty: Medium

Topic: Heap / Priority Queue

## Description

I first combine nums2 and nums1 using zip() so that each pair contains values from the same index. Then I sort the pairs in descending order based on nums2.

I create a min-heap to keep track of the largest k values from nums1 and use total to calculate their sum. I loop through the sorted pairs and add each nums1 value to the heap and total. If the heap contains more than k elements, I remove the smallest value and subtract it from total.

Whenever the heap contains exactly k elements, I calculate the score by multiplying total by the current nums2 value. I update maximum whenever I find a larger score. Finally, I return maximum.

## Example

Input: nums1 = [1, 3, 3, 2], nums2 = [2, 1, 3, 4], k = 3

Output: 12

Explanation:

After combining the arrays and sorting the pairs in descending order based on nums2, we get:

[(4, 2), (3, 3), (2, 1), (1, 3)]

We select the three largest nums1 values while processing the sorted pairs.

The selected nums1 values are [2, 3, 3], so their sum is 8.

The minimum selected nums2 value is 2.

Score = 8 × 2 = 16.

Therefore, the maximum score is 16.

## Analysis

1. Combining nums1 and nums2 using zip() takes O(n) time.

2. Sorting the pairs in descending order takes O(n log n) time.

3. Initializing the heap, total, and maximum takes O(1) time and space.

4. The for loop visits all n pairs, taking O(n) iterations.

5. Adding each nums1 value using heappush() takes O(log k) time when the heap contains at most k elements.

6. Checking whether the heap contains more than k elements takes O(1) time.

7. Removing the smallest element using heappop() takes O(log k) time when removal is needed.

8. Updating total and calculating the score take O(1) time per iteration.

9. Updating maximum using max() takes O(1) time per iteration.

Total Time Complexity: O(n log n), because sorting dominates the heap operations.

Space Complexity: O(n), because the sorted pairs require O(n) space and the heap requires O(k) space.

## Edge Cases

1. k = 1 – Returns the maximum possible score by selecting one pair.

2. k = len(nums1) – All elements must be selected, so the score is the sum of nums1 multiplied by the minimum value in nums2.

3. nums1 = [1, 1, 1], nums2 = [1, 2, 3], k = 2 – Returns 2 because the largest possible sum is 2 and the minimum selected nums2 value is 1.