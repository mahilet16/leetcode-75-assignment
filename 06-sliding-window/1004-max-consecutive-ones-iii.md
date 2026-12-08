# 1004. Max Consecutive Ones III

Difficulty: Medium  
Topic:Sliding Window

## 1. Description

In this problem, we need to find the longest consecutive section of ones by changing at most `k` zeros into ones.

- I used `left` and `right` pointers to create a sliding window.
- I counted the zeros inside the window.
- If the number of zeros became greater than `k`, I moved `left` forward.
- When a zero left the window, I decreased the zero count.
- I calculated the window length and updated `max_length`.

## 2. Example

**Input:**
```python
nums = [1, 1, 0, 1, 1, 0, 1]
k = 1
```

**Output:**
```python
5
```

**Explanation:**

By changing one zero, we can get five consecutive ones from `[1, 1, 0, 1, 1]`.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Initialize variables → O(1)
- The `right` loop → O(n)
- Checking and updating the zero count → O(1) per iteration
- The `left` pointer moves forward at most n times in total → O(n)
- Calculating the window length and maximum → O(1) per iteration

Total:

O(1) + O(n) + O(n) + O(n)

= O(n)

**Space Complexity: O(1)**

Only a fixed number of variables are used, so the extra space is constant.

## 4. Edge Cases

1. The array contains only ones.
2. The array contains only zeros.
3. `k = 0`, so no zeros can be changed.
4. `k` equals the number of zeros.
5. The longest valid section is at the beginning or end of the array.