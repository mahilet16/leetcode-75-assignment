# 345. Reverse Vowels of a String

Difficulty: Easy

Topic: String / Two Pointers

Programming Language: Python 3

Submission Status: Accepted

## 1. Problem Explanation

In this problem, we are given a string, and we have to reverse only the vowels in it. The other characters, especially the consonants, should stay in their original positions.

The vowels include both lowercase and uppercase letters (a, e, i, o, u).

For example:

Input: `s = "hello"`

Output: `"holle"`

In this example, the vowels 'e' and 'o' exchange their positions, while the other letters remain unchanged.

## 2. Key Idea / Pattern

To solve this problem, I used the Two Pointers technique.

I started by creating two pointers. The first one, called `left`, starts at the beginning of the string, while the second one, called `right`, starts at the end.

The left pointer moves forward until it finds a vowel, and the right pointer moves backward until it also finds a vowel. Once both pointers find vowels, I swap their positions.

I continue doing this until the two pointers meet or cross each other.

## 3. Step-by-Step Approach

First, I stored all lowercase and uppercase vowels in a variable called `vowels`.

Since Python strings cannot be modified directly, I converted the given string into a list using `list(s)`.

Then I initialized `left = 0` and `right = len(s) - 1` so that the two pointers start from opposite ends.

I used a while loop that continues as long as `left < right`. Inside the loop, the left pointer moves forward until it finds a vowel, while the right pointer moves backward until it finds one too.

After finding two vowels, I swapped their positions using:

`s[left], s[right] = s[right], s[left]`

Then I moved both pointers toward the center and repeated the same process.

Finally, I converted the list back into a string using `"".join(s)` and returned the result.

## 4. Example Walkthrough

Let's take the input `"hello"`.

At the beginning, the left pointer is at index 0, where the character is 'h', and the right pointer is at index 4, where the character is 'o'.

Since 'h' is not a vowel, the left pointer moves forward to index 1, where it finds 'e'.

The right pointer is already pointing to 'o', which is also a vowel.

Now both pointers have found vowels, so I swap 'e' and 'o'.

The string becomes `"holle"`.

After that, both pointers continue moving toward the center. When they meet or cross each other, the loop stops.

The final output is `"holle"`.

## 5. Time and Space Complexity

Time Complexity: O(n)

The solution takes O(n) time because both pointers move through the string from opposite directions. Each character is checked at most a constant number of times. Converting the list back into a string also takes O(n) time.

Space Complexity: O(n)

I converted the original string into a list so that I could change individual characters. This list requires additional space depending on the length of the string. Therefore, the space complexity is O(n).

## 6. Edge Cases

I also considered different situations that the solution should handle, such as:

1. A string that does not contain any vowels.
2. A string containing only vowels.
3. A string containing just one character.
4. A string containing uppercase vowels.
5. An empty string.
6. A string containing repeated vowels.

## 7. Attempts and Mistakes

In my first attempt, I made a few mistakes that I had to correct.

First, I tried changing the characters of the original string directly using their indexes. I later learned that Python strings are immutable, so I converted the string into a list instead.

I also used `while left != right` as my loop condition. This was not correct because the pointers could cross each other without becoming equal. I changed it to `while left < right`.

Another mistake was moving both pointers without checking whether they had found vowels. I corrected this by making each pointer move independently until it finds a vowel.

Finally, I had a problem with swapping the characters. My first approach overwrote the original value before I could use it. I learned to use Python's tuple unpacking to swap two values correctly:

`s[left], s[right] = s[right], s[left]`

Through these mistakes, I understood how the Two Pointers technique works and why the movement of each pointer must follow the conditions of the problem.

## Proof of Acceptance

Problem: 345. Reverse Vowels of a String

Platform: LeetCode

Language: Python 3

Result: Accepted

Test Cases Passed: 481 / 481

Runtime: 15 ms

Runtime Percentile: 75.45%

Memory: 13.49 MB

Memory Percentile: 92.13%

Submission Date: December 3, 2026

The screenshots showing the successful test run and the accepted submission are saved in the screenshots folder of this repository.