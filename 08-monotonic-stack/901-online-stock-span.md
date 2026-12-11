# 901. Online Stock Span

Difficulty: Medium  
Topic: Monotonic Stack

## 1. Description

In this problem, we receive stock prices one at a time. For each price, we need to find how many consecutive days, including today, had prices less than or equal to today's price.

- I created an initializer using `__init__()` to keep the stack and current day between function calls.
- I used `self.stack` to store each stock price and its index as a pair.
- I used a `while` loop to remove previous prices that are smaller than or equal to today's price.
- If the stack is not empty, I calculate the span by subtracting the last remaining index from the current day.
- If the stack is empty, I calculate the span using `self.day + 1`.
- I added today's price and index to the stack.
- Finally, I increased the day and returned the span.

## 2. Example

**Input:**
```python
prices = [100, 80, 60, 70, 60, 75, 85]
```

**Output:**
```python
[1, 1, 1, 2, 1, 4, 6]
```

**Explanation:**
- 100 has a span of 1.
- 80 has a span of 1 because 100 is higher.
- 60 has a span of 1 because 80 is higher.
- 70 has a span of 2 because 60 is smaller.
- 60 has a span of 1 because 70 is higher.
- 75 has a span of 4.
- 85 has a span of 6.

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n) amortized per sequence of n calls**

- Creating the empty stack → O(1)
- Initializing the day counter → O(1)
- The `while` loop → O(n) total because each price is pushed once and popped at most once.
- Calculating the span → O(1) per call.
- Appending a price and index → O(1) amortized per call.
- Increasing the day → O(1).

Total for n calls: O(n).

**Space Complexity: O(n)**

- The stack stores price and index pairs.
- In the worst case, all n prices remain in the stack.

Total: O(n).

## 4. Edge Cases

1. `[100, 80, 60]` → `[1, 1, 1]` (prices keep decreasing).
2. `[10, 20, 30]` → `[1, 2, 3]` (prices keep increasing).
3. `[50, 50, 50]` → `[1, 2, 3]` (all prices are equal).
4. `[75]` → `[1]` (only one price).