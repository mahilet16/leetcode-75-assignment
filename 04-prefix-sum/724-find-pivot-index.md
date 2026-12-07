# 724. Find Pivot Index

Difficulty: Easy  
Topic:Prefix Sum

## 1. Description

In this problem, we need to find an index where the sum of the numbers on the left equals the sum of the numbers on the right.

- I used `sum(nums)` to calculate the total sum.
- I initialized `left = 0` to track the left sum.
- I used a for loop to check each index.
- I calculated the right sum by subtracting the left sum and current number from the total.
- If both sums were equal, I returned the index.
- Otherwise, I updated the left sum.
- If no pivot index was found, I returned `-1`.

## 2. Example

**Input:** `nums = [1,7,3,6,5,6]`

At index 3:

- Left sum = 1 + 7 + 3 = 11
- Right sum = 5 + 6 = 11

**Output:** `3`

## 3. Analysis

### Complexity Analysis

- `sum(nums)`: O(n)
- Initializing variables: O(1)
- Looping through the array: O(n)
- Calculating and comparing sums: O(1) per iteration
- Updating left sum: O(1) per iteration

**Total Time Complexity:**

O(n) + O(1) + O(n) = **O(n)**

**Space Complexity:**

O(1) because only a few extra variables are used.

## 4. Edge Cases

1. An array with only one element.
2. No pivot index exists.
3. The pivot index is the first element.
4. The pivot index is the last element.
5. An array containing negative numbers.