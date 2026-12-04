# 443. String Compression

Difficulty: Medium  
Topic: String / Two Pointers

## 1. Description

In this problem, we are given a list of characters, and we have to compress consecutive repeated characters.

- First, I initialized `count = 1` to count repeated characters.
- I created an empty list called `combined` to store the compressed characters.
- I used a for loop to compare each character with the next one.
- If the characters are the same, I increase the count.
- If they are different, I add the character to the list.
- If the count is greater than 1, I also add the count as separate digits using `extend(str(count))`.
- Finally, I copied the compressed characters back into the original list and returned the new length.

## 2. Example

Input: `["a","a","a","b","b","c"]`

- The character `a` appears three times, so it becomes `a, 3`.
- The character `b` appears twice, so it becomes `b, 2`.
- The character `c` appears once, so it stays as `c`.

Output: `["a","3","b","2","c"]`

Returned length: `5`

## 3. Analysis
## Complexity Analysis

**Time Complexity: O(n)**

- The first for loop visits every character once: O(n).
- Appending characters and count digits takes O(n) total across the loop.
- The second for loop copies the compressed characters back: O(n).

Therefore: O(n) + O(n) + O(n) = **O(n)**.

**Space Complexity: O(n)**

- The combined list stores the compressed characters.
- In the worst case, it can contain n characters.

Therefore: **O(n)** auxiliary space.

## 4. Edge Cases

1. A list containing only one character.
2. A list with no repeated characters.
3. A list where all characters are the same.
4. A character repeated more than nine times.
5. An empty list.