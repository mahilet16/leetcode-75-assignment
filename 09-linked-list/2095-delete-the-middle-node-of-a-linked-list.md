# 2095. Delete the Middle Node of a Linked List

Difficulty: Medium  
Topic: Linked List

## 1. Description

In this problem, we are given a linked list, and we need to delete its middle node.

- First, I checked if the list has only one node. If it does, I return `None`.
- I initialized `slow` and `fast` at the head and `previous` as `None`.
- I used two pointers: `slow` moves one step, while `fast` moves two steps.
- I updated `previous` before moving `slow` so it remembers the node before the middle.
- When the loop finishes, `slow` points to the middle node.
- I used `previous.next = slow.next` to skip the middle node.
- Finally, I returned `head`.

## 2. Example

**Input:**
```python
head = [1, 2, 3, 4, 5]
```

The middle node is `3`. I delete it by connecting `2` directly to `4`.

**Output:**
```python
[1, 2, 4, 5]
```

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Checking `head.next`: O(1)
- Initializing the pointers: O(1)
- The `while` loop visits the linked list: O(n)
- Updating `previous.next`: O(1)
- Returning `head`: O(1)

Total:

O(1) + O(1) + O(n) + O(1) + O(1) = **O(n)**

**Space Complexity: O(1)**

- `slow`, `fast`, and `previous` use constant space.
- No additional list or data structure is used.

## 4. Edge Cases

1. `[1]` → `[]`
2. `[1, 2]` → `[1]`
3. `[1, 2, 3]` → `[1, 3]`
4. `[1, 2, 3, 4, 5]` → `[1, 2, 4, 5]`