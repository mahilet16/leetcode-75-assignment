# 1456. Maximum Number of Vowels in a Substring of Given Length

Difficulty: Medium  
Topic:Sliding Window

## 1. Description

In this problem, we need to find the maximum number of vowels in any consecutive substring of length `k`.

- I counted the vowels in the first window.
- I used `count` to keep track of the current number of vowels.
- I moved the window one position at a time.
- I removed the vowel leaving the window and added the new vowel entering it.
- I updated `max_count` whenever I found a larger count.

## 2. Example

**Input:**
```python
s = "abciiidef"
k = 3
```

**Output:**
```python
3
```

**Explanation:**

The substring `"iii"` contains 3 vowels, which is the maximum.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- `max_count = 0` → O(1)
- `vowels = "aeiouAEIOU"` → O(1)
- First loop → O(k)
- `count = max_count` → O(1)
- Second loop → O(n-k)
- Each vowel check and count update → O(1)
- `return max_count` → O(1)

Total:

O(1) + O(1) + O(k) + O(1) + O(n-k) + O(1)

= O(n)

**Space Complexity: O(1)**

Only a fixed number of variables are used, so the extra space stays constant.

## 4. Edge Cases

1. The string contains no vowels.
2. All characters in the window are vowels.
3. `k = 1`.
4. `k` equals the length of the string.
5. The maximum number of vowels is in the last window.