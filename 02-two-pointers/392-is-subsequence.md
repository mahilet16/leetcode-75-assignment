# 392. Is Subsequence

Difficulty: Easy  
Topic: Two Pointers / String

## 1. Description

In this problem, we are given two strings, `s` and `t`. We have to check whether all characters of `s` appear in `t` in the same order.

- First, I initialized two pointers, `i` and `j`, at index 0.
- I used a while loop to go through both strings.
- If the characters at both pointers match, I increase `i`.
- I increase `j` every time to continue checking the next character in `t`.
- Finally, I return `True` if all characters in `s` have been matched.

## 2. Example

Input: `s = "abc"`, `t = "ahbgdc"`

- First, `a` matches `a`.
- Then I skip `h` and find `b`.
- Finally, I skip `g` and `d` and find `c`.
- All characters are found in the correct order.

Output: `True`

## 3. Analysis

## Complexity Analysis

**Time Complexity: O(n)**

Let n be the length of string t and m be the length of string s.

- Initializing the two pointers takes O(1).
- The while loop moves j through t at most n times.
- Pointer i increases at most m times.
- Each comparison takes O(1).

Therefore: O(n) + O(m) = O(n + m).

Since m cannot exceed n for a successful subsequence, the time complexity is **O(n)**.

**Space Complexity: O(1)**

- Only two pointers, i and j, are used.
- No additional list, string, or data structure is created.

Therefore: **O(1)** auxiliary space.

## 4. Edge Cases

1. An empty `s` string.
2. An empty `t` string.
3. Both strings are empty.
4. Characters appear in a different order.
5. Both strings are identical.