# LeetCode 338 – Counting Bits

Difficulty: Easy

Topic: Dynamic Programming, Bit Manipulation

## Description

I create a result list of size n + 1 and initialize all its values to zero. I use a for loop to go through each number from 1 to n. For every number, I calculate the number of 1s in its binary representation by adding the result of the number divided by 2 to the remainder when divided by 2. Finally, I return the result list.

## Example

Input: n = 5

Output: [0, 1, 1, 2, 1, 2]

Explanation:

0 in binary is 0, which has zero 1s.

1 in binary is 1, which has one 1.

2 in binary is 10, which has one 1.

3 in binary is 11, which has two 1s.

4 in binary is 100, which has one 1.

5 in binary is 101, which has two 1s.

## Analysis

1. Creating the result list with n + 1 elements takes O(n) time and O(n) space.

2. The for loop runs n times, from 1 to n, taking O(n) time.

3. Calculating i // 2 and i % 2 takes O(1) time per iteration.

4. Accessing result[i // 2] and updating result[i] each take O(1) time per iteration.

Total Time Complexity: O(n).

Space Complexity: O(n), because the result list stores n + 1 values.

## Edge Cases

1. n = 0 – Returns [0] because zero has no 1s in its binary representation.

2. n = 1 – Returns [0, 1].

3. n = 2 – Returns [0, 1, 1].

4. n = 5 – Returns [0, 1, 1, 2, 1, 2].