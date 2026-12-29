# LeetCode 1493 – Longest Subarray of 1's After Deleting One Element

Difficulty: Medium

Topic: Sliding Window

## Description

I use the sliding window technique to find the longest subarray containing at most one zero. I keep track of the number of zeros using the zeros variable. If the window contains more than one zero, I move the left pointer forward until the window becomes valid again. I calculate the maximum length using right - left because we must delete exactly one element from the subarray.

## Example

Input: nums = [1, 1, 0, 1]

Output: 3

Explanation:

The longest subarray after deleting one element is [1, 1, 1]. We delete the zero from the original array, leaving three consecutive ones.

## Analysis

1. Initializing left, zeros, and maximum takes O(1) time.

2. The for loop visits every element once, taking O(n) time.

3. Checking whether the current element is zero takes O(1) time per iteration.

4. The while loop moves the left pointer forward when the window contains more than one zero. Across the entire algorithm, the left pointer moves at most n times, taking O(n) time in total.

5. Updating maximum using max() takes O(1) time per iteration.

Total Time Complexity: O(n), because both pointers move forward at most n times.

Space Complexity: O(1), because only three variables are used regardless of the input size.

## Edge Cases

1. [1, 1, 1, 1] – Returns 3 because exactly one element must be deleted.

2. [0, 0, 0] – Returns 0 because deleting one zero still leaves only zeros.

3. [1, 0, 1] – Returns 2 after deleting the zero.

4. [0, 1, 1, 1, 0] – Returns 3 after deleting one zero and keeping the longest valid subarray.