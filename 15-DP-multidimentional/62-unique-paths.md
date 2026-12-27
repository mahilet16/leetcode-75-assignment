Difficulty: Medium

Topic: Dynamic Programming

## Description

I used a list called dp to store the number of ways to reach each position in a row.

I initialized every position with 1 because there is only one way to reach any cell in the first row or first column: moving in one direction.

I used two nested loops to go through the grid. For each position, I added dp[j] and dp[j-1]. The value of dp[j] represents the number of ways from above, while dp[j-1] represents the number of ways from the left.

I repeated this process until I reached the last position and returned dp[n-1] as the total number of unique paths.

## Example

Input: m = 3, n = 3

Output: 6

Explanation:

There are 6 different ways for the robot to reach the bottom-right corner of a 3 × 3 grid when it can only move right or down.

## Analysis

- Creating the dp list takes O(n) time and O(n) space.
- The outer loop runs m-1 times.
- The inner loop runs n-1 times for each outer iteration.
- Each inner loop iteration performs one addition and one assignment, both taking O(1) time.
- Returning dp[n-1] takes O(1) time.

Total Time Complexity: O(m × n)

Total Space Complexity: O(n), because the dp list stores n values.

## Edge Cases

- If m = 1, there is only one possible path.
- If n = 1, there is only one possible path.
- If m = 3 and n = 3, the result is 6.
- If both dimensions are larger, the algorithm calculates the number of paths by adding the ways from above and from the left.