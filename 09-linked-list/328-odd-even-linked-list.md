# 328. Odd Even Linked List

Difficulty: Medium  
Topic: Linked List 

## 1. Description

In this problem, we are given a linked list, and we need to rearrange it so that nodes at odd positions come first, followed by nodes at even positions.

- First, I checked if the list is empty or has only one node.
- I initialized `odd` at the head and `even` at the second node.
- I saved `even_head` to remember the beginning of the even list.
- I used a while loop to rearrange the connections between the odd and even nodes.
- I moved `odd` and `even` forward to their next positions.
- Finally, I connected the end of the odd list to `even_head` and returned `head`.

## 2. Example

**Input:**
```python
[10, 20, 30, 40, 50]
```

- Odd positions: `[10, 30, 50]`
- Even positions: `[20, 40]`

**Output:**
```python
[10, 30, 50, 20, 40]
```

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Checking the edge cases: O(1)
- Initializing the pointers: O(1)
- The while loop visits the nodes: O(n)
- Connecting the odd list to the even list: O(1)
- Returning the head: O(1)

Total:

O(1) + O(1) + O(n) + O(1) + O(1) = **O(n)**

**Space Complexity: O(1)**

- I used only three pointers: `odd`, `even`, and `even_head`.
- No additional list or data structure was created.

## 4. Edge Cases

1. `[]` → `[]`
2. `[1]` → `[1]`
3. `[1, 2]` → `[1, 2]`
4. `[1, 2, 3, 4]` → `[1, 3, 2, 4]`
5. `[1, 2, 3, 4, 5]` → `[1, 3, 5, 2, 4]`