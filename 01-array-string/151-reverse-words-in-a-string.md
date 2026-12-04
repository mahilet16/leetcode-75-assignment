# 151. Reverse Words in a String

Difficulty: Medium  
Topic: String / Two Pointers

## 1. Description

In this problem, we are given a string containing words separated by spaces. We have to reverse the order of the words and remove unnecessary spaces.

- First, I used `split()` to separate the string into individual words.
- The `split()` method also removes extra spaces at the beginning, end, and between words.
- I initialized two pointers: `first = 0` and `last = len(word) - 1`.
- I used a while loop to swap the first and last words.
- I continued moving the pointers toward each other until they met.
- Finally, I used `" ".join(word)` to combine the words with only one space between them.

## 2. Example

Input: `"  hi   i am   mahilet  "`

- First, `split()` separates the words and removes unnecessary spaces.
- The words become `["hi", "i", "am", "mahilet"]`.
- I swap the first and last words.
- Then I continue swapping until the order is reversed.

Output: `"mahilet am i hi"`

## 3. Analysis

## Complexity Analysis

**Time Complexity: O(n)**

- split() goes through the input string: O(n).
- The while loop reverses the words using two pointers: O(k), where k is the number of words.
- join() combines the words into a string: O(n).

Since k cannot be greater than n:

Therefore: O(n) + O(k) + O(n) = **O(n)**.

**Space Complexity: O(n)**

- split() creates a list of words.
- The list and the resulting string require space proportional to the input size.

Therefore: **O(n)** auxiliary space.

## 4. Edge Cases

1. A string containing only one word.
2. A string with extra spaces.
3. An empty string.
4. A string with multiple words.
5. A string with leading and trailing spaces.