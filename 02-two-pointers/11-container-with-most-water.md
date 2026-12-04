# 11. Container With Most Water

**Difficulty:** Medium  
**Topic:** Two Pointers

## 1. Description

In this problem, I had to find two lines that can hold the maximum amount of water.

## 2. Approach

- I used two pointers, `left` and `right`, starting at opposite ends.
- I calculated the area using the distance between them and the shorter height.
- I updated `max_area` whenever I found a larger area.
- I moved the pointer with the shorter height.
- I repeated this until the pointers met.

## 3. Example

Input: `height = [2, 7, 4, 5, 6]`
first for 2 and 6 we have area of 8
then we move the left pointer to 7 and we get area of 18
so max area updates to  it
then we move the right pointer backward and we get area of 10 still max is 18
lastly the right moves back to 4 and area becomes 4 
so our final output becomes 18 

Output: `18`

## 4. Complexity Analysis

## Complexity Analysis

**Time Complexity: O(n)**

- Initializing left, right, and max_area takes O(1).
- The while loop continues while left is less than right.
- In every iteration, either left or right moves one position.
- Each iteration performs constant-time operations, including calculating the area and comparing heights.
- The pointers move at most n positions in total.

Therefore: O(1) + O(n) = **O(n)**.

**Space Complexity: O(1)**

- Only three variables are used: left, right, and max_area.
- No additional list or data structure is created.

Therefore: **O(1)** auxiliary space.
## 5. Edge Cases

- A list with only two heights.
- All heights are equal.
- One height is zero.
- Different heights.