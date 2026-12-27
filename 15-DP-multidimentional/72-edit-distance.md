Difficulty: Medium

Topic: Dynamic Programming

## Description

I used a two-dimensional list called dp to store the minimum number of operations needed to convert one string into another.

First, I initialized the table with zeros. Then I filled the first column with the number of characters in word1 and the first row with the number of characters in word2 because converting an empty string requires deleting or inserting characters.

I used two nested loops to compare the characters of both strings.

If the characters match, I copied the value from the previous diagonal position because no additional operation is needed.

If the characters do not match, I used min() to choose the cheapest option among deleting, inserting, or replacing a character, then added 1 for the operation.

Finally, I returned the last value in the table as the minimum number of operations required.

## Example

Input: word1 = "horse", word2 = "ros"

Output: 3

Explanation:

One possible way to convert horse into ros is:

- Replace h with r: horse becomes rorse.
- Delete r: rorse becomes rose.
- Delete e: rose becomes ros.

Total operations = 3.

## Analysis

- Creating the two-dimensional dp table takes O(m × n) time and O(m × n) space.
- Initializing the first column takes O(m) time.
- Initializing the first row takes O(n) time.
- The nested loops process m × n positions.
- Each character comparison, min() operation, addition, and assignment takes O(1) time.
- Returning the last table value takes O(1) time.

Total Time Complexity: O(m × n)

Total Space Complexity: O(m × n), because the dp table stores (m + 1) × (n + 1) values.

## Edge Cases

- If both strings are empty, the result is 0.
- If word1 is empty, the result is the length of word2.
- If word2 is empty, the result is the length of word1.
- If both strings are identical, the result is 0.
- If the strings have completely different characters, the algorithm calculates the minimum number of insertions, deletions, and replacements needed.