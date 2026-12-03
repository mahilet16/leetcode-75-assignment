# 151. Reverse Words in a String

**Difficulty:** Medium  
**Topic:** String Manipulation / Two Pointers  
**Language:** Python 3

## 1. Problem Explanation
The task is to reverse the order of words in a sentence. Extra spaces should be removed, leaving only one space between words.

**Example:**
- Input: `"  hello   world  "`
- Output: `"world hello"`

## 2. Key Idea
I used `split()` to separate the sentence into words, then used two pointers to reverse their order.

## 3. Approach
First, I used `s.split()` to remove unnecessary spaces and store the words in a list. I placed one pointer at the beginning and another at the end. Then, I swapped the words while moving both pointers toward the middle. Finally, I used `" ".join(word)` to combine the reversed words with single spaces.

## 4. Example Walkthrough
Input: `"hello world"`

- After `split()`: `["hello", "world"]`
- After swapping: `["world", "hello"]`
- Final result: `"world hello"`

## 5. Complexity
- **Time:** O(n), because the words are processed and joined.
- **Space:** O(n), because a list is created to store the words.

## 6. Edge Cases
- Extra spaces at the beginning or end.
- Multiple spaces between words.
- A sentence containing only one word.
- An empty string.

## 7. Mistakes and What I Learned
At first, I tried reversing the characters instead of the words. I learned that `split()` separates a sentence into words and `" ".join()` combines them with exactly one space.