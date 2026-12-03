# 345. Reverse Vowels of a String

**Difficulty:** Easy

**Topic:** String / Two Pointers

**Programming Language:** Python 3

**Submission Status:** Accepted

---

## 1. Problem in My Own Words

The problem gives us a string and asks us to reverse only the vowels in that string.

The vowels are:

- a, e, i, o, u
- A, E, I, O, U

All consonants and other characters must remain in their original positions.

### Example

**Input:**
```python
s = "hello"
```

**Output:**
```text
"holle"
```

Explanation: The vowels 'e' and 'o' exchange their positions.

---

## 2. Key Idea / Pattern

The main technique used to solve this problem is the Two Pointers technique.

We use two pointers:

- `left`: starts at the beginning of the string.
- `right`: starts at the end of the string.

Both pointers move toward the center.

The left pointer searches for a vowel from the beginning, while the right pointer searches for a vowel from the end.

When both pointers find vowels, we swap their positions.

---

## 3. Step-by-Step Approach

1. Store all lowercase and uppercase vowels in a string called `vowels`.
2. Convert the original string into a list because Python strings are immutable.
3. Initialize `left = 0`.
4. Initialize `right = len(s) - 1`.
5. Continue while `left < right`.
6. Move the left pointer forward until it finds a vowel.
7. Move the right pointer backward until it finds a vowel.
8. Swap the two vowels.
9. Move both pointers toward the center.
10. Convert the list back into a string using `"".join(s)`.
11. Return the final string.

---

## 4. Walkthrough on an Example

**Input:**
```python
s = "hello"
```

Initially:

- `left = 0`
- `right = 4`

The first character is `h`, which is not a vowel. Therefore, the left pointer moves to index 1.

The character at index 1 is `e`, which is a vowel.

The right pointer starts at index 4, where the character is `o`, also a vowel.

We swap `e` and `o`.

The string becomes:

```text
holle
```

The pointers continue moving toward the center. They eventually cross, so the loop terminates.

**Final Output:**
```text
"holle"
```

---

## 5. Complexity Analysis

### Time Complexity: O(n)

The two pointers move through the string from opposite directions.

Each character is examined at most a constant number of times.

Therefore, the time complexity is O(n), where n is the length of the string.

### Space Complexity: O(n)

We convert the original string into a list of characters.

The list requires additional space proportional to the length of the string.

Therefore, the space complexity is O(n).

---

## 6. Edge Cases

The solution should also handle:

- A string containing no vowels.
- A string containing only vowels.
- A string containing one character.
- A string containing uppercase vowels.
- An empty string.
- A string containing repeated vowels.

Examples:

| Input | Output |
|---|---|
| "hello" | "holle" |
| "leetcode" | "leotcede" |
| "aA" | "Aa" |
| "rhythm" | "rhythm" |
| "aeiou" | "uoiea" |

---

## 7. Attempts and Mistakes

### First Attempt

My initial solution had several problems:

1. I tried modifying a string directly using an index. Python strings are immutable.
2. I used `while left != right`, which does not correctly handle pointers crossing.
3. I moved both pointers without checking whether they had found vowels.
4. I did not correctly swap the two characters.

### What I Learned

- Python strings are immutable.
- Lists allow individual elements to be modified.
- Two Pointers can search from opposite directions.
- Pointer movement must depend on the problem conditions.
- Python supports swapping using tuple unpacking:

```python
s[left], s[right] = s[right], s[left]
```

These corrections helped me develop the accepted solution.

---

## Proof of Acceptance

- **Problem:** 345. Reverse Vowels of a String
- **Platform:** LeetCode
- **Language:** Python 3
- **Result:** Accepted

See the corresponding screenshots in the repository's `screenshots` folder.