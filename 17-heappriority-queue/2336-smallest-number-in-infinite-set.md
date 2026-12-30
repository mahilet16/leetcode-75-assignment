# LeetCode 2336 – Smallest Number in Infinite Set

Difficulty: Medium

Topic: Heap / Priority Queue

## Description

I use a min-heap to store numbers that have been added back to the set. I initialize an empty heap, a current variable starting from 1, and a set to keep track of numbers already added to the heap.

In the popSmallest method, I first check whether the heap contains any numbers. If it does, I remove and return the smallest number using heappop() and remove it from the added set. If the heap is empty, I return the current number and increase current by one.

In the addBack method, I check whether the given number is smaller than current and is not already in the added set. If both conditions are true, I add the number to the heap and record it in the set.

## Example

Operations:

SmallestInfiniteSet()

popSmallest()

addBack(1)

popSmallest()

popSmallest()

Output: 1, None, 1, 2

Explanation:

Initially, the set contains all positive integers starting from 1.

The first popSmallest() removes and returns 1.

The addBack(1) operation adds 1 back into the set because it was previously removed.

The next popSmallest() removes and returns 1 again.

The final popSmallest() returns 2 because it is now the smallest available number.

## Analysis

1. Initializing the heap, current variable, and added set takes O(1) time and space.

2. Checking whether the heap is empty takes O(1) time.

3. Removing the smallest number using heapq.heappop() takes O(log n) time, where n is the number of elements in the heap.

4. Removing a number from the added set takes O(1) average time.

5. Returning current and increasing it by one takes O(1) time.

6. Checking whether a number is smaller than current and not in the added set takes O(1) average time.

7. Adding a number using heapq.heappush() takes O(log n) time.

8. Adding a number to the set takes O(1) average time.

Total Time Complexity:
- popSmallest(): O(log n) when the heap is not empty, otherwise O(1).
- addBack(): O(log n) when a number is added, otherwise O(1).

Space Complexity: O(n), where n is the number of numbers stored in the heap and added set.

## Edge Cases

1. Calling popSmallest() repeatedly without using addBack() returns 1, 2, 3, 4, and so on.

2. Calling addBack(1) before 1 has been removed does not change the set.

3. Calling addBack(1) multiple times after removing it only adds it once.

4. Calling popSmallest() after adding back a smaller number returns that number before returning larger numbers.