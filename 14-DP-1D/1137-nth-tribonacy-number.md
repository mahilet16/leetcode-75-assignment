# LeetCode 1137 – N-th Tribonacci Number

Difficulty: Easy

Topic: Dynamic Programming

## Description

I used three variables to keep track of the previous three numbers in the Tribonacci sequence.

I first checked the base cases. If n was 0, I returned 0. If n was 1 or 2, I returned 1.

For the remaining values, I used a for loop starting from 3. In each iteration, I added the previous three numbers to calculate the next number.

After calculating the next number, I updated the three variables by moving their values forward. I continued this process until I reached n, then returned the final value.

## Example

Input: n = 5

Output: 7

Explanation:

The sequence starts with 0, 1, 1.

- T3 = 0 + 1 + 1 = 2
- T4 = 1 + 1 + 2 = 4
- T5 = 1 + 2 + 4 = 7

Therefore, the answer is 7.

## Analysis

Time Complexity:

- Checking the base cases takes O(1).
- Initializing the three variables takes O(1).
- The for loop runs n - 2 times, which takes O(n).
- Updating the variables takes O(1) per iteration.

Total Time Complexity: O(n)

Space Complexity:

- Only three variables and a loop variable are used.
- No additional list or data structure is needed.

Total Space Complexity: O(1)

## Edge Cases

- n = 0: Returns 0.
- n = 1: Returns 1.
- n = 2: Returns 1.
- n = 3: Returns 2.
- Larger values of n: Calculates the sequence using the previous three numbers.