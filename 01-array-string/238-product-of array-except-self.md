# 238. Product of Array Except Self

Difficulty: Medium  
Topic: Array / string

## 1. Description

In this problem, we need to return an array where each element is the product of all the other elements, without using division.

- I initialized a result list with 1s.
- I used a first loop to calculate the prefix products.
- I stored the current prefix in the result before multiplying it by the current number.
- I used a second loop moving backward to calculate the suffix products.
- I multiplied each result element by the suffix.
- Finally, I returned the result list.

## 2. Example

**Input:** `nums = [1,2,3,4]`

- Prefix products: `[1,1,2,6]`
- Suffix products: `[24,12,4,1]`
- Multiplying them gives `[24,12,8,6]`.

**Output:** `[24,12,8,6]`

## 3. Analysis

### Complexity Analysis

- Initializing the result list: O(n)
- First loop: O(n)
- Second loop: O(n)
- Each multiplication and assignment: O(1) per iteration.

**Total Time Complexity:**

O(n) + O(n) + O(n) = **O(n)**

**Space Complexity:**

O(1) auxiliary space, excluding the output list.

## 4. Edge Cases

1. An array containing zeros.
2. An array containing negative numbers.
3. An array with only two elements.
4. An array containing repeated numbers.
5. An array containing no zeros.