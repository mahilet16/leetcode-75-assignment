# 2215. Find the Difference of Two Arrays

Difficulty: Easy  
Topic:hash-map/set

## 1. Description

In this problem, we need to find the numbers that exist in one array but not in the other.

- I converted both arrays into sets to remove duplicates.
- I created two empty lists to store the differences.
- I used a for loop to check each number in the first set.
- If a number was not in the second set, I added it to `diff1`.
- I repeated the same process for the second set.
- Finally, I returned both lists.

## 2. Example

**Input:** `nums1 = [1,2,3]`, `nums2 = [2,4,5]`

- Numbers only in the first array: `[1,3]`
- Numbers only in the second array: `[4,5]`

**Output:** `[[1,3],[4,5]]`

## 3. Analysis

### Complexity Analysis

Let n be the length of `nums1` and m be the length of `nums2`.

- Converting both arrays into sets: O(n + m) average.
- Initializing two empty lists: O(1).
- First loop: O(n) average.
- Second loop: O(m) average.
- Appending results: O(1) amortized per element.

**Total Time Complexity:**

O(n + m) + O(n) + O(m) = **O(n + m)** average.

**Space Complexity:**

O(n + m) because the sets and result lists require extra space.

## 4. Edge Cases

1. Both arrays contain the same numbers.
2. Both arrays are empty.
3. One array is empty.
4. Arrays contain duplicate numbers.
5. No numbers are shared between the arrays.