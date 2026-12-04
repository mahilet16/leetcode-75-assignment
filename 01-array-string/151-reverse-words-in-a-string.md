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

**Time Complexity: O(n)**

Splitting the string, reversing the words, and joining them all take linear time.

**Space Complexity: O(n)**

I used a list to store the individual words, which requires additional space.

## 4. Edge Cases

1. A string containing only one word.
2. A string with extra spaces.
3. An empty string.
4. A string with multiple words.
5. A string with leading and trailing spaces.