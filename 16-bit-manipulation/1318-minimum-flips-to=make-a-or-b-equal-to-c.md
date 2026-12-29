# LeetCode 1318 – Minimum Flips to Make a OR b Equal to c

Difficulty: Medium

Topic: Bit Manipulation

## Description

I use bit manipulation to find the minimum number of flips needed to make the bitwise OR of a and b equal to c. I initialize a result variable to zero and use a while loop to check the binary digits of all three numbers. I extract the last bit of each number using the AND operator with 1. If the bit in c is 1, I need at least one of the corresponding bits in a or b to be 1. If both are zero, I add one flip. If the bit in c is 0, both corresponding bits in a and b must be zero, so I add the number of 1s between those two bits. After checking each position, I shift all three numbers one position to the right and continue until all become zero. Finally, I return the total number of flips.

## Example

Input: a = 2, b = 6, c = 5

Output: 3

Explanation:

The binary representations are:

a = 010

b = 110

c = 101

At the first bit position, a and b are 0 and 0, but c is 1. Therefore, one flip is needed.

At the second bit position, a and b are 1 and 1, but c is 0. Therefore, two flips are needed.

At the third bit position, a and b are 0 and 1, and c is 1. No flip is needed because their OR already gives 1.

Total flips = 1 + 2 + 0 = 3.

## Analysis

1. Initializing result with zero takes O(1) time and O(1) space.

2. The while loop processes the binary digits of the largest number. It runs O(log(max(a, b, c))) times.

3. Extracting the last bit of each number using the AND operator takes O(1) time per iteration.

4. Checking the conditions and updating result takes O(1) time per iteration.

5. Shifting a, b, and c one position to the right takes O(1) time per iteration.

6. Returning the result takes O(1) time.

Total Time Complexity: O(log(max(a, b, c))), because each iteration processes one binary digit.

Space Complexity: O(1), because only a fixed number of variables are used.

## Edge Cases

1. a = 0, b = 0, c = 0 – Returns 0 because the OR result is already equal to c.

2. a = 0, b = 0, c = 1 – Returns 1 because one bit needs to be changed to 1.

3. a = 1, b = 1, c = 0 – Returns 2 because both bits need to be changed to 0.

4. a = 1, b = 0, c = 1 – Returns 0 because the OR result is already equal to c.