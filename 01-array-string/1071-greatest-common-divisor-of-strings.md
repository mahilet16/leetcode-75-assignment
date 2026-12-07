# 1071. Greatest Common Divisor of Strings

Difficulty: Easy  
Topic: Array/strings

## 1. Description

In this problem, we are given two strings and need to find the largest string that can be repeated to form both strings.

- First, I checked whether combining the strings in different orders gives the same result.
- If the results are different, I returned an empty string.
- I used the lengths of both strings to calculate their GCD.
- I used the Euclidean algorithm to find the GCD.
- Finally, I used string slicing to return the common string.

## 2. Example

Input:

`str1 = "ABCABC"`

`str2 = "ABC"`

- Both strings can be formed by repeating `"ABC"`.
- Their lengths are 6 and 3.
- The GCD of 6 and 3 is 3.
- I returned the first 3 characters.

Output: `"ABC"`

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n + m)**

Let `n` be the length of `str1` and `m` be the length of `str2`.

- String concatenation and comparison take O(n + m).
- Calculating the GCD using the Euclidean algorithm takes O(log(min(n, m))).
- String slicing takes O(min(n, m)).

Therefore, the overall time complexity is **O(n + m)**.

**Space Complexity: O(n + m)**

- String concatenation creates temporary strings: O(n + m).
- The returned substring can use O(min(n, m)) space.

Therefore, the overall auxiliary space complexity is **O(n + m)**.

## 4. Edge Cases

1. Both strings are identical.
2. One string is longer than the other.
3. The strings have no common repeating pattern.
4. One string is made by repeating the other.
5. Both strings contain a single character.