# 1679. Max Number of K-Sum Pairs

**Difficulty:** Medium  
**Topic:** Two Pointers / Sorting

## 1. Description

In this problem, I had to find the maximum number of pairs whose sum equals `k`. Each number can only be used once.

## 2. Approach

- First, I sorted the array using `nums.sort()`.
- I initialized two pointers, `left` at the beginning and `right` at the end.
- I compared the sum of the two numbers with `k`.
- If the sum was smaller than `k`, I moved `left` forward.
- If the sum was greater than `k`, I moved `right` backward.
- If the sum equaled `k`, I increased `count` and moved both pointers.
- Finally, I returned the total number of pairs.

## 3. Example

Input: `nums = [2, 3, 1, 4, 3]`, `k = 6`

After sorting: `[1, 2, 3, 3, 4]`

- 1 + 4 = 5, so I moved left.
- 2 + 4 = 6, so I counted one pair.
- 3 + 3 = 6, so I counted another pair.

Output: `2`

## 4. Complexity Analysis

**Time Complexity: O(n log n)**

- Sorting the array takes O(n log n).
- The two-pointer loop takes O(n) because each pointer moves toward the other at most n times.
- The remaining operations take O(1).

Therefore: O(n log n) + O(n) + O(1) = **O(n log n)**.

**Space Complexity: O(n)**

- Python's sorting implementation may use O(n) auxiliary space in the worst case.
- The pointers and count variable use O(1) space.

Therefore: **O(n)** auxiliary space.

## 5. Edge Cases

- An array with only two numbers.
- No pair adds up to `k`.
- Duplicate numbers.
- All numbers are the same.
- An empty array.