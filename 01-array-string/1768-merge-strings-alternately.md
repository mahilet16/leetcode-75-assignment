# 1768. Merge Strings Alternately

**Difficulty:** Easy

**Topic:** String / Two Pointers

**Programming Language:** Python 3

## 1. Problem Explanation

In this problem, we are given two strings, and we need to combine their characters alternately, starting with the first string. If one string is longer, its remaining characters should be added at the end.

Example:

Input: `word1 = "abc", word2 = "pqr"`

Output: `"apbqcr"`

## 2. Key Idea

I used the Two Pointers technique. My approach was to first compare the lengths of the two strings and identify which one was longer and which one was shorter.

## 3. Approach

First, I created two pointers, `pointer1` and `pointer2`, starting at index 0. I then compared the lengths of the strings and stored the longer string in `largest` and the shorter one in `lowest`.

I created an empty list called `merged` to store the characters. Using a for loop based on the length of the shorter string, I added one character from each string alternately and moved both pointers forward.

After that, I calculated the difference between the lengths of the two strings using `diff`. I used another loop to add the remaining characters from the longer string.

Finally, I used `"".join(merged)` to convert the list into a string and returned the result.

## 4. Time and Space Complexity

**Time Complexity: O(n + m)**

The solution visits all characters from both strings once.

**Space Complexity: O(n + m)**

The merged list stores all characters from both strings.

## 5. Edge Cases

- Both strings have the same length.
- The first string is longer.
- The second string is longer.
- One string is empty.
- Both strings are empty.

## 6. What I Learned

I learned how to use two pointers to access characters from two different strings. I also practiced comparing string lengths and handling the remaining characters when the strings have different lengths.

Finally, I learned how to use a list to build a result and convert it into a string using `join()`.

## Proof of Acceptance

Platform: LeetCode

Problem: 1768. Merge Strings Alternately

Language: Python 3

Result: Accepted
i placed the proof in screenshouts folder.