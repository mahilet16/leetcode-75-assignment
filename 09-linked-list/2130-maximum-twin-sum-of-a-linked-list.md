# 2130. Maximum Twin Sum of a Linked List

Difficulty: Medium  
Topic: Linked List 

## 1. Description

In this problem, we are given an even-length linked list. We need to find the maximum sum of twin nodes. The first node is paired with the last node, the second with the second-last, and so on.

- First, I used `slow` and `fast` pointers to find the middle of the linked list.
- I reversed the second half of the linked list using `previous` and `current`.
- I used `first = head` and `second = previous` to start traversing both halves.
- I added the values of the matching twin nodes.
- I used `maximum` to keep track of the largest twin sum.
- Finally, I returned the maximum sum.

## 2. Example

**Input:** `head = [10,20,30,40,50,60]`

After reversing the second half:

`60 → 50 → 40`

Twin sums:

- 10 + 60 = 70
- 20 + 50 = 70
- 30 + 40 = 70

**Output:** `70`

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(n)**

- Finding the middle takes O(n/2).
- Reversing the second half takes O(n/2).
- Calculating the twin sums takes O(n/2).

Total:

`O(n/2) + O(n/2) + O(n/2) = O(3n/2) = O(n)`

**Space Complexity: O(1)**

- Only a fixed number of pointers and variables are used.
- The second half is reversed in place without creating another list.

## 4. Edge Cases

1. A linked list with only two nodes.
2. A linked list where all values are equal.
3. A linked list where the maximum twin sum occurs in the middle.
4. A linked list with different positive node values.