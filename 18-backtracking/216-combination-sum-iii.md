# LeetCode 216 – Combination Sum III

Difficulty: Medium

Topic: Backtracking

## Description

I used backtracking to find combinations of k different numbers from 1 to 9 whose sum is equal to n.

I started choosing numbers from 1 and moved forward so that I would not use the same number more than once or create duplicate combinations.

Whenever I reached k numbers, I checked whether their sum was equal to n. If it was, I added a copy of the combination to the result.

After exploring each choice, I removed the last number and continued trying other possibilities.

## Example

Input:
k = 3
n = 7

Output:
[[1, 2, 4]]

Explanation:

1 + 2 + 4 = 7

The combination contains exactly 3 different numbers, and their sum is 7.

## Analysis

Time Complexity:

- Creating the result list takes O(1).
- The backtracking function explores combinations of numbers from 1 to 9.
- Appending a number to the combination takes O(1).
- Removing the last number using pop() takes O(1).
- Checking the length and sum takes O(1).
- Copying a valid combination takes O(k).
- Since there are at most 9 numbers, the search is bounded by the combinations of these 9 numbers.

Total Time Complexity: O(2^9 * k)

Space Complexity:

- The combination list stores at most k numbers, so it takes O(k).
- The recursive calls can go at most k levels deep, taking O(k).
- The result list stores all valid combinations.

Auxiliary Space Complexity: O(k), excluding the result list.

## Edge Cases

- If k is greater than 9, no valid combination exists.
- If n is too small or too large to be formed using k different numbers, return an empty list.
- If no combination adds up to n, return an empty list.
- Each number can only be used once in a combination.