# 443. String Compression

**Difficulty:** Medium  
**Topic:** String / Two Pointers  
**Language:** Python 3

## 1. Problem Explanation
The task is to compress a list of characters by replacing consecutive repeated characters with the character and its count.

**Example:**
- Input: `["a","a","a","b","b","c"]`
- Output: `["a","3","b","2","c"]`
- Return: `5`

## 2. Key Idea
I used a counter to count consecutive repeated characters and a temporary list to store the compressed result.

## 3. Approach
First, I initialized `count` to 1 and created an empty list called `combined`. I used a for loop to compare each character with the next one. If they were equal, I increased the count. Otherwise, I added the character to `combined` and added its count if it appeared more than once. Then I reset the count to 1.

Finally, I copied the compressed characters into the original list and returned the length of the compressed result.

## 4. Example Walkthrough
For `["a","a","a","b","b"]`:

- Three `a` characters become `"a", "3"`.
- Two `b` characters become `"b", "2"`.

Final result: `["a","3","b","2"]`

## 5. Complexity
- **Time:** O(n), because I go through the characters and copy the result.
- **Space:** O(n), because I use an additional list.

## 6. Edge Cases
- A single character.
- No repeated characters.
- All characters are the same.
- A character repeated more than 9 times.

## 7. Attempts and Mistakes
At first, I had an index error when checking the next character. I also learned that `append()` adds a complete string as one element, while `extend()` adds each digit separately. This helped me handle counts such as 12 correctly.