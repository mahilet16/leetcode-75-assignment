# 739. Daily Temperatures

Difficulty: Medium  
Topic:Monotonic Stack

## 1. Description

In this problem, we are given a list of daily temperatures. We need to find how many days we must wait until a warmer temperature. If there is no warmer day, we return `0`.

- I created an `answer` list filled with zeros to store the results.
- I used a `stack` to store the indexes of days that are still waiting for a warmer temperature.
- I used a `for` loop to check each day.
- Inside the `while` loop, I compared the current temperature with the temperature at the last index in the stack.
- If the current temperature was warmer, I removed that index using `pop()` and calculated the waiting days using `i - previous`.
- Finally, I added the current index to the stack and returned the answer.

## 2. Example

**Input:**
```python
temperatures = [70, 72, 68, 75]
```

**Output:**
```python
[1, 2, 1, 0]
```

**Explanation:**
- 70 waits 1 day for 72.
- 72 waits 2 days for 75.
- 68 waits 1 day for 75.
- 75 has no warmer day, so the answer is 0.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- `answer = [0] * len(temperatures)` → O(n)
- `stack = []` → O(1)
- The `for` loop visits every index → O(n)
- The `while` loop → O(n) total because each index is pushed once and popped at most once.
- `stack.append(i)` → O(1) per iteration.
- `return answer` → O(1)

Total: O(n) + O(n) + O(n) = **O(n)**

**Space Complexity: O(n)**

- `answer` stores n results → O(n)
- `stack` can store up to n indexes → O(n)

Total: O(n) + O(n) = **O(n)**

## 4. Edge Cases

1. `[90, 80, 70]` → `[0, 0, 0]` (no warmer days).
2. `[70, 80, 90]` → `[1, 1, 0]` (temperatures keep increasing).
3. `[75]` → `[0]` (only one day).