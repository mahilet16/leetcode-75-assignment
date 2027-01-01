# LeetCode 2352 – Equal Row and Column Pairs

Difficulty: Medium

Topic: Hashing

## Description

I used a dictionary to store each row of the grid and count how many times it appears.

Since lists cannot be used as dictionary keys, I converted each row into a tuple before storing it.

Then I used a loop to extract each column. I collected the elements from the same column index across all rows and converted the column into a tuple.

After that, I checked whether the column existed in the dictionary. If it existed, I added its stored frequency to the count because the same row could appear more than once.

Finally, I returned the total number of equal row and column pairs.

## Example

Input:

grid = [[3, 2], [2, 3]]

Output:

2

Explanation:

The rows are [3, 2] and [2, 3].

The columns are [3, 2] and [2, 3].

Both columns match the stored rows, so there are 2 equal pairs.

## Analysis

Time Complexity:

- Initializing the dictionary and count takes O(1).
- The first loop visits n rows.
- Converting each row into a tuple takes O(n).
- Dictionary insertion and lookup take O(1) on average.
- Therefore, storing all rows takes O(n²).
- The second loop visits n columns.
- The inner loop collects n elements for each column, taking O(n²) overall.
- Converting each column into a tuple takes O(n) per column, included in O(n²) overall.
- Dictionary lookups take O(1) on average for each column, so all lookups take O(n).

Total Time Complexity: O(n²).

Space Complexity:

- The dictionary stores up to n row tuples, each containing n elements, taking O(n²).
- The temporary column list and tuple take O(n) space.

Total Space Complexity: O(n²).

## Edge Cases

- If no row matches any column, return 0.
- If a row appears multiple times, count all matching pairs.
- If multiple columns match the same row, count each matching column separately.
- If every row matches every column, return n².