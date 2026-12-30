# LeetCode 17 – Letter Combinations of a Phone Number

Difficulty: Medium

Topic: Backtracking

## Description

I use backtracking to generate all possible letter combinations for the given digits. First, I check whether the input is empty. If it is empty, I return an empty list.

I create a dictionary called phone to store the letters associated with each digit. I also create an empty result list to store the completed combinations.

I define a backtrack function that takes index and combination as parameters. The index tells me which digit I am currently processing, while combination stores the letters selected so far.

If index becomes equal to the length of digits, it means I have selected one letter for every digit, so I append the completed combination to the result list and return.

Otherwise, I get the letters associated with the current digit and use a for loop to try each letter. For every letter, I call backtrack again with the next index and the updated combination.

Finally, I call backtrack starting from index 0 with an empty combination and return the result list.

## Example

Input: digits = "23"

Output: ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]

Explanation:

Digit 2 represents abc, and digit 3 represents def.

I combine every letter from abc with every letter from def.

The possible combinations are ad, ae, af, bd, be, bf, cd, ce, and cf.

## Analysis

1. Checking whether digits is empty takes O(1) time.

2. Creating the phone dictionary takes O(1) time and space because it contains a fixed number of digit mappings.

3. Creating the result list takes O(1) time and space initially.

4. The backtrack function explores every possible combination. Since each digit can represent at most four letters, the maximum number of combinations is O(4^n).

5. Constructing each completed combination takes O(n) time because it contains n characters.

6. Appending each completed combination to the result list takes O(n) time in total for copying the combination.

7. The recursion depth is O(n), because one recursive call is made for each digit.

Total Time Complexity: O(n × 4^n), where n is the number of digits.

Space Complexity: O(n × 4^n) for storing the result combinations, with O(n) additional recursion space.

## Edge Cases

1. digits = "" – Returns an empty list because there are no digits to process.

2. digits = "2" – Returns ["a", "b", "c"] because digit 2 represents three letters.

3. digits = "7" – Returns ["p", "q", "r", "s"] because digit 7 represents four letters.

4. digits = "23" – Returns nine possible combinations by combining the letters of both digits.