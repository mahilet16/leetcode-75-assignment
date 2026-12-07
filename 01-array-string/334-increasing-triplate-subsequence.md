# 334. Increasing Triplet Subsequence

Difficulty: Medium  
Topic: Array/string

## 1. Description

In this problem, we need to check if the array contains three numbers in increasing order. They don't have to be next to each other.

- I initialized `first` and `second` with infinity.
- I used a for loop to check each number.
- If the number is smaller than or equal to `first`, I updated `first`.
- Otherwise, if it is smaller than or equal to `second`, I updated `second`.
- If it is greater than both, I returned `True` because an increasing triplet was found.
- If the loop finishes without finding one, I returned `False`.

## 2. Example

**Input:** `nums = [2,1,5,0,4,6]`

- `first` becomes 0.
- `second` becomes 4.
- The number 6 is greater than both.

**Output:** `True`

## 3. Analysis

### Complexity Analysis

- Initializing `first` and `second`: O(1)
- Looping through the array: O(n)
- Each comparison and assignment: O(1)

**Total Time Complexity:**

O(1) + O(n) = **O(n)**

**Space Complexity:**

O(1) because only two variables are used.

## 4. Edge Cases

1. An array with fewer than three elements.
2. An array with all equal numbers.
3. An array in descending order.
4. An array containing negative numbers.
5. An increasing triplet with other numbers between its elements.