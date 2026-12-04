# 345. Reverse Vowels of a String

Difficulty: Easy
Topic: String / Two Pointers

## 1. description
In this problem, we are given a string, and we have to reverse only the vowels in it. The other characters, especially the consonants, should stay in their original positions.
- First, i stored all lowercase and uppercase vowels in a variable called `vowels`.
- i converted the given string into a list using `list(s)`.
- Then i initialized `left = 0` and `right = len(s) - 1` so that the two pointers start from opposite ends.
- i used a while loop that continues as long as `left < right`. Inside the loop, the left pointer moves forward until it finds a vowel, while the right pointer moves backward until it finds one too.
- After finding two vowels, I swapped their positions using:
s[left], s[right] = s[right], s[left]
- Finally, i converted the list back into a string using `"".join(s)` and returned the result.

## 2.exapmple
 input = "hello"
- At the beginning, the left pointer is at index 0, where the character is 'h', and the right pointer is at index 4, where the character is 'o'.
- Since 'h' is not a vowel, the left pointer moves forward to index 1, where it finds 'e'.
- The right pointer is already pointing to 'o', which is also a vowel.
- Now both pointers have found vowels, so I swap 'e' and 'o'.
- The string becomes `"holle"`.

## 3.analysis
# Time Complexity: O(n)
The solution takes O(n) time because both pointers move through the string from opposite directions. Each character is checked at most a constant number of times.
# Space Complexity: O(n)
I converted the original string into a list so that I could change individual characters. This list requires additional space depending on the length of the string. Therefore, the space complexity is O(n).

## 4. Edge Cases
1. A string that does not contain any vowels.
2. A string containing only vowels.
3. A string containing just one character.
4. A string containing uppercase vowels.
5. An empty string.
6. A string containing repeated vowels.


