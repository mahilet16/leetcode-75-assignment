# LeetCode 136 – Single Number

Difficulty: Easy

Topic: Bit Manipulation

## Description

I use the XOR operator to find the number that appears only once in the list. I initialize a result variable with zero and loop through every number in the list. For each number, I apply the XOR operation with the result and update it. Since XOR of two identical numbers is zero, all numbers that appear twice cancel each other out. The number that appears only once remains as the final result.

## Example

Input: nums = [4, 1, 2, 1, 2]

Output: 4

Explanation:

0 ^ 4 = 4

4 ^ 1 = 5

5 ^ 2 = 7

7 ^ 1 = 6

6 ^ 2 = 4

The repeated numbers cancel each other out because a number XORed with itself gives zero. Therefore, only 4 remains.

## Analysis

1. Initializing result with zero takes O(1) time and O(1) space.

2. The for loop visits every element in the list once, taking O(n) time.

3. Applying the XOR operation takes O(1) time per iteration.

4. Returning the final