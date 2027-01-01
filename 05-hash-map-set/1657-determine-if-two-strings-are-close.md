# LeetCode 1657 – Determine if Two Strings Are Close

Difficulty: Medium

Topic: Hashing

## Description

I first checked whether the two strings have the same length. If their lengths are different, I returned False.

Then I created two dictionaries to count the occurrences of each character in both strings. I used one loop to count the characters in both words at the same time.

After counting, I compared the dictionary keys to check whether both strings contain exactly the same distinct characters.

Finally, I sorted the frequency values of both dictionaries and compared them. If the sorted frequencies were equal, I returned True; otherwise, I returned False.

## Example

Input:

word1 = "abc"
word2 = "bca"

Output:

True

Explanation:

Both strings contain the same characters, and each character appears once in both strings. Therefore, they are close.

## Analysis

Time Complexity:

- Checking the lengths of both strings takes O(1).
- Creating the two dictionaries takes O(1).
- The loop visits n characters and counts both strings. Each dictionary operation takes O(1) on average, so the loop takes O(n).
- Comparing the dictionary keys takes O(u) on average.
- Extracting the frequency values takes O(u).
- Sorting the two frequency lists takes O(u log u).
- Comparing the sorted frequency lists takes O(u).

Total Time Complexity: O(n + u log u), where n is the length of the strings and u is the number of distinct characters.

Space Complexity:

- The two dictionaries store u distinct characters each, taking O(u).
- The two frequency lists store u values each, taking O(u).

Total Space Complexity: O(u).

## Edge Cases

- If the strings have different lengths, return False.
- If the strings contain different distinct characters, return False.
- If both strings contain the same characters with matching frequency distributions, return True.
- If both strings are identical, return True.
- If both strings are empty, return True.