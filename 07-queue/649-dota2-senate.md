# 649. Dota2 Senate

Difficulty: Medium  
Topic: Queue

## 1. Description

In this problem, we are given a string containing `R` and `D`. Each senator bans one senator from the opposite party. We need to find which party wins.

- I imported `deque` to efficiently manage the queues.
- I created two queues, `radiant` and `dire`, to store the indices of each party.
- I used `popleft()` to remove the first senator from each queue.
- I compared their indices to determine who acts first.
- The senator with the smaller index survives and is added back with `n` to represent their next turn.
- The process continues until one party's queue becomes empty.

## 2. Example

**Input:** `senate = "DRRD"`

- Radiant indices: `[1, 2]`
- Dire indices: `[0, 3]`
- Dire at index `0` acts first and bans Radiant at index `1`.
- Dire at index `3` then faces Radiant at index `2`.
- Radiant at index `2` acts first and bans Dire at index `3`.

**Output:** `"Dire"`

## 3. Analysis

### Complexity Analysis

**Time Complexity:**

- Creating two empty queues: O(1)
- Getting the string length: O(1)
- The `for` loop: O(n)
- Each `append()` operation: O(1)
- Each `popleft()` operation: O(1)
- The `while` loop processes each senator at most once: O(n)
- Final condition check: O(1)

Total: O(1) + O(n) + O(n) + O(1) = **O(n)**

**Space Complexity:**

- The two queues store at most n senator indices.
- Therefore, **O(n)** auxiliary space.

## 4. Edge Cases

1. Only Radiant senators: `"RRR"` → `"Radiant"`
2. Only Dire senators: `"DDD"` → `"Dire"`
3. One senator from each party: `"RD"` → `"Radiant"`