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

**Time Complexity: O(n)**

I go through string `t` only once, so the time depends on its length. and n is number of inputs in s not in t.

**Space Complexity: O(1)**

I only used two pointer variables and did not create another list or string.

## 4. Edge Cases

1. An empty `s` string.
2. An empty `t` string.
3. Both strings are empty.
4. Characters appear in a different order.
5. Both strings are identical.