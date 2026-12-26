
# 2390. Removing Stars From a String

Difficulty: Medium

Topic: Stack

## Description

I solved this problem using a list as a stack. I went through each character in the string. If the character was not a star, I added it to the stack using append(). If it was a star, I removed the last character using pop().

After processing all the characters, I used join() to combine the remaining characters into a string and returned the result.

## Example

Input: s = "leet**cod*e"

Output: "lecoe"

I added each normal character to the stack and removed the last character whenever I encountered a star. After processing the entire string, the remaining characters formed "lecoe".

## Analysis

Time Complexity:

- Iterating through the string takes O(n).
- Appending a character to the stack takes O(1) per operation.
- Removing the last character using pop() takes O(1) per operation.
- Joining the remaining characters takes O(n).

Total Time Complexity: O(n).

Space Complexity: O(n) because the stack can store up to n characters.

## Edge Cases

- Empty string: Return an empty string.
- String without stars: Return the original string.
- String with consecutive stars: Remove one character for each star.
- String with all characters removed: Return an empty string.
