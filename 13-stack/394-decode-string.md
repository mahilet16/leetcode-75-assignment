# LeetCode 394 – Decode String

Difficulty: Medium

Topic: Stack

## Description

I used a stack to decode the string. I went through each character one at a time.

When I found a digit, I used it to build the repetition number. I multiplied the existing number by 10 before adding the new digit so that the code could also handle numbers with multiple digits.

When I found an opening bracket, I saved the current result and repetition number in the stack. Then I reset the variables to start building the string inside the brackets.

When I found a closing bracket, I removed the saved repetition number and previous string from the stack. I repeated the current string the required number of times and joined it with the previous string.

For ordinary letters, I added them directly to the result.

## Example

Input: 3[a2[c]]

Output: accaccacc

Explanation:

The inner expression 2[c] becomes cc. I then combine it with a to get acc. Finally, I repeat acc three times to get accaccacc.

## Analysis

Time Complexity:

- Looping through the input string takes O(n).
- Checking each character and updating the number takes O(1) per character.
- Stack append() and pop() operations take O(1) each.
- Building and repeating strings takes time proportional to the length of the resulting strings. In the worst case, the decoded output can be exponentially larger than the encoded input.

Total Time Complexity: O(k), where k is the length of the decoded output.

Space Complexity:

- The stack stores previous strings and repetition numbers.
- The result stores the decoded string.
- In the worst case, the space required is proportional to the decoded output length.

Total Space Complexity: O(k), where k is the length of the decoded output.

## Edge Cases

- Empty input string.
- A string without any brackets, such as abc.
- A single repetition, such as 3[a].
- Multiple-digit repetition numbers, such as 12[a].
- Nested brackets, such as 3[a2[c]].
- Strings containing multiple encoded sections, such as 2[ab]3[cd].