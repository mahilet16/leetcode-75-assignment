# 1431. Kids With the Greatest Number of Candies

Difficulty: Easy  
Topic: Array/string

## 1. Description

In this problem, we are given a list of candies and extra candies. We need to check whether each child can have the greatest number of candies after receiving all the extra candies.

- First, I initialized `greatest = 0`.
- I used a for loop to find the greatest number of candies.
- Then, I used another for loop to check each child's candies plus the extra candies.
- If the result was greater than or equal to the greatest value, I changed that element to `True`.
- Otherwise, I changed it to `False`.
- Finally, I returned the list.

## 2. Example

Input:

`candies = [2,3,5,1,3]`

`extraCandies = 3`

- The greatest number of candies is 5.
- Child 1: 2 + 3 = 5 → True
- Child 2: 3 + 3 = 6 → True
- Child 3: 5 + 3 = 8 → True
- Child 4: 1 + 3 = 4 → False
- Child 5: 3 + 3 = 6 → True

Output: `[True,True,True,False,True]`

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Initializing `greatest = 0` takes O(1).
- The first for loop visits all n elements: O(n).
- The second for loop also visits all n elements: O(n).
- Each comparison and assignment takes O(1).

Therefore:

O(1) + O(n) + O(n) = **O(n)**.

**Space Complexity: O(1)**

- I used only the `greatest` variable and loop variables.
- I modified the original list instead of creating another list.

Therefore, the auxiliary space complexity is **O(1)**.

## 4. Edge Cases

1. All children have the same number of candies.
2. Only one child is given candies.
3. Extra candies are zero.
4. Only one child can reach the greatest number.
5. Every child can reach or exceed the greatest number.