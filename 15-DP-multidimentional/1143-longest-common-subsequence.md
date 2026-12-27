Difficulty: Medium

Topic: Dynamic Programming

## Description

I used a two-dimensional list called dp to store the length of the longest common subsequence between the two strings.

I initialized the table with zeros. Then I used two nested loops to compare the characters of both strings.

If the characters match, I add 1 to the value from the previous diagonal position. If they do not match, I take the maximum value between the cell above and the cell to the left.

I repeated this process until I reached the last cell of the table, then returned its value as the length of the longest common subsequence.

## Example

Input: text1 = "abcde", text2 = "ace"

Output: 3

Explanation:

The longest common subsequence is "ace" because these three characters appear in both strings in the same order.

## Analysis

- Creating the two-dimensional dp table takes O(m × n) time and O(m × n) space.
- The outer loop runs m times.
- The inner loop runs n times for each outer iteration.
- Each character comparison, addition, max() operation, and assignment takes O(1) time.
- Returning the last cell takes O(1) time.

Total Time Complexity: O(m × n)

Total Space Complexity: O(m × n), because the dp table stores (m + 1) × (n + 1) values.

## Edge Cases

- If either string is empty, the result is 0.
- If both strings are identical, the result is the length of either string.
- If the strings have no common characters, the result is 0.
- If the strings have some common characters in the same order, the algorithm returns the length of their longest common subsequence.