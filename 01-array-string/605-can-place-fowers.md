# 605. Can Place Flowers

Difficulty: Easy  
Topic: Array/string

## 1. Description

In this problem, we are given a flowerbed where `0` means an empty plot and `1` means a plot already has a flower. We need to check if we can plant `n` more flowers without placing them next to each other.

- First, I initialized `count = 0` to track the number of flowers planted.
- I used a for loop to check each position.
- I checked whether the current position and its neighboring positions were empty.
- I handled the first and last positions separately.
- If a position was suitable, I planted a flower by changing its value to `1`.
- I increased the count and finally checked whether it was enough to plant all the required flowers.

## 2. Example

Input:

`flowerbed = [1,0,0,0,1]`

`n = 1`

- The first and last positions already have flowers.
- The middle position is empty and has empty neighbors.
- I planted one flower there.

Output: `True`

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Initializing the counter takes O(1).
- The for loop visits each position once: O(n).
- Checking neighboring positions takes O(1) per iteration.
- Updating the flowerbed and count takes O(1).

Therefore:

O(1) + O(n) = **O(n)**.

**Space Complexity: O(1)**

- I only used a counter and loop variable.
- I modified the original flowerbed instead of creating another list.

Therefore: **O(1)** auxiliary space.

## 4. Edge Cases

1. The flowerbed contains only one position.
2. The first or last position is empty.
3. Two empty positions are next to each other.
4. No additional flowers are needed.
5. There is not enough space to plant all the required flowers.