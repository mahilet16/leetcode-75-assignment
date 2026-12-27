Difficulty: Medium

Topic: Dynamic Programming

## Description

I used three variables, first, second, and third, to keep track of the number of ways to tile boards of different widths.

I started with the base values first = 1, second = 1, and third = 2. For each new width, I calculated the total number of ways using the formula 2 * third + first.

After calculating total, I updated the three variables to move to the next width. I also used modulo 10^9 + 7 to keep the result within the required limit. Finally, I returned third as the answer.

## Example

Input: n = 3

Output: 5

Explanation:

There are 5 different ways to completely cover a 2 × 3 board using domino and tromino pieces.

## Analysis

- Initializing the three variables takes O(1) time and O(1) space.
- The for loop runs from 3 to n, processing each width once.
- Multiplication, addition, modulo, and variable updates take O(1) time per iteration.
- Returning third takes O(1) time.

Total Time Complexity: O(n)

Total Space Complexity: O(1), because I only use a fixed number of variables regardless of the input size.

## Edge Cases

- If n = 1, return 1.
- If n = 2, return 2.
- If n = 3, return 5.
- For larger values of n, the loop calculates the number of possible tilings using the previous values.