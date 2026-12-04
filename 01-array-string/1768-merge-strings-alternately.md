# 1768. Merge Strings Alternately

Difficulty: Easy  
Topic: String / Two Pointers

## 1. Description

In this problem, we are given two strings, and we have to combine them by taking one character from each string alternately.

- First, I initialized two pointers to keep track of the positions in both strings.
- I compared the lengths of the strings to identify the longer and shorter strings.
- I used a list called `merged` to store the characters.
- I used a for loop to take characters alternately from both strings and added them to the list.
- After the loop, I added the remaining characters from the longer string.
- Finally, I used `"".join(merged)` to convert the list into a string.

## 2. Example

Input: `word1 = "abc"`, `word2 = "pqrs"`

- First, I take `a` from the first string and `p` from the second.
- Then I take `b` and `q`.
- Next, I take `c` and `r`.
- The second string still has `s`, so I add it at the end.

Output: `"apbqcrs"`

## 3. Analysis

**Time Complexity: O(n + m)**

I visit each character in both strings once, so the time depends on the total length of the two strings.

**Space Complexity: O(n + m)**

I used a separate list to store the merged characters, so the extra space depends on the total length of both strings.

# Edge Cases

1. Both strings have the same length.
2. The first string is longer.
3. The second string is longer.
4. One string is empty.
5. Both strings are empty.