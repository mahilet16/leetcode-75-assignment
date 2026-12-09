# 643. Maximum Average Subarray I

Difficulty: Easy  
Topic:Sliding Window

## 1. Description

In this problem, we need to find the maximum average of any consecutive group of `k` elements.

- I calculated the sum of the first `k` elements.
- I used `max_sum` to store the largest window sum.
- I moved the window one position at a time.
- I removed the element leaving the window and added the new element.
- I updated `max_sum` whenever I found a larger sum.
- Finally, I divided the maximum sum by `k` to get the average.

## 2. Example

**Input:**
```python
nums = [1, 12, -5, -6, 50, 3]
k = 4
```

**Output:**
```python
12.75
```

**Explanation:**

The window `[12, -5, -6, 50]` has the largest sum, which is `51`.

Average = 51 / 4 = 12.75.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- `sum(nums[:k])` → O(k)
- `max_sum = summ` → O(1)
- Sliding window loop → O(n-k)
- Updating the window sum → O(1) per iteration
- Finding the maximum → O(1) per iteration
- Final division → O(1)

Total:

O(k) + O(n-k) + O(1)

= O(n)

**Space Complexity: O(1)**

Only a fixed number of variables are used, so the auxiliary space is constant.

## 4. Edge Cases

1. All numbers are negative.
2. `k = 1`.
3. `k` equals the length of the array.
4. All numbers are the same.
5. The maximum average is found in the last window.