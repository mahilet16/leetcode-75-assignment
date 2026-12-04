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
## Complexity Analysis

**Time Complexity: O(n + m)**

- Comparing the lengths takes O(1).
- The first loop runs up to the length of the shorter string: O(min(n, m)).
- The second loop adds the remaining characters: O(|n - m|).
- Joining the merged list takes O(n + m).

Therefore: O(min(n, m)) + O(|n - m|) + O(n + m) = **O(n + m)**.

**Space Complexity: O(n + m)**

- The merged list stores all characters from both strings.
- The resulting string also contains n + m characters.

Therefore: **O(n + m)** auxiliary space.

# Edge Cases

1. Both strings have the same length.
2. The first string is longer.
3. The second string is longer.
4. One string is empty.
5. Both strings are empty.