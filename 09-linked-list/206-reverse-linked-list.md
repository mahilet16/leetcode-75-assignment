# 206. Reverse Linked List

Difficulty: Easy  
Topic: Linked List ![alt text](image.png)

## 1. Description

In this problem, we are given a linked list, and we need to reverse the direction of its connections.

- First, I initialized `previous` as `None` and `current` as `head`.
- I used a while loop to go through each node.
- I saved `current.next` in `next_node` so I wouldn't lose the remaining nodes.
- I changed `current.next` to point to `previous`.
- I moved `previous` and `current` forward.
- Finally, I returned `previous` because it points to the new head.

## 2. Example

**Input:**
```python
[10, 20, 30, 40, 50]
```

I changed the direction of the links so that the last node becomes the first node.

**Output:**
```python
[50, 40, 30, 20, 10]
```

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Initializing pointers: O(1)
- The while loop visits each node once: O(n)
- Saving the next node: O(1) per iteration
- Reversing the connection: O(1) per iteration
- Moving the pointers: O(1) per iteration
- Returning the new head: O(1)

Total:

O(1) + O(n) + O(1) = **O(n)**

**Space Complexity: O(1)**

- I used only three pointers: `previous`, `current`, and `next_node`.
- No additional list was created.

## 4. Edge Cases

1. `[]` → `[]`
2. `[1]` → `[1]`
3. `[1, 2]` → `[2, 1]`
4. `[1, 2, 3]` → `[3, 2, 1]`