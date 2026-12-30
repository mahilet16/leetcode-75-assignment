# LeetCode 2462 – Total Cost to Hire K Workers

Difficulty: Medium

Topic: Heap / Priority Queue

## Description

I use two min-heaps to find the workers with the lowest hiring costs. The left heap stores workers from the beginning of the costs list, while the right heap stores workers from the end.

I use two pointers, i and j, to keep track of the next available workers from each side. I first add up to candidates workers from the left and then up to candidates workers from the right. Each heap stores the worker's cost and original index so that when two workers have the same cost, the worker with the smaller index is selected.

I use a loop to hire exactly k workers. I compare the smallest costs at the beginning of both heaps and remove the worker with the lower cost. If the costs are equal, Python compares their indexes and selects the smaller one. After hiring a worker, I add the next available worker from the same side if there are still workers between i and j. I add each selected worker's cost to total and finally return the total hiring cost.

## Example

Input: costs = [17, 12, 10, 2, 7, 2, 11, 20, 8], k = 3, candidates = 4

Output: 11

Explanation:

The first four workers from the left have costs [17, 12, 10, 2].

The first four workers from the right have costs [2, 11, 20, 8].

The smallest available cost is 2. There are two workers with this cost, so the worker with the smaller original index is selected.

After hiring the worker at index 3, the next available worker from the left is added.

The next smallest available cost is 2 at index 5.

The next smallest available cost is 7 at index 4.

Total cost = 2 + 2 + 7 = 11.

## Analysis

1. Initializing the two heaps and the pointers takes O(1) time and space.

2. Adding the initial candidates from both ends takes O(candidates log candidates) time in the worst case because each heappush() operation takes O(log candidates).

3. The hiring loop runs exactly k times.

4. Comparing the smallest elements of the two heaps takes O(1) time per iteration.

5. Removing a worker using heappop() takes O(log candidates) time.

6. Adding the next available worker using heappush() takes O(log candidates) time.

7. Updating the total cost takes O(1) time per iteration.

Total Time Complexity: O(candidates log candidates + k log candidates), which can be written as O((candidates + k) log candidates).

Space Complexity: O(candidates), because the two heaps together store at most 2 × candidates workers.

## Edge Cases

1. costs = [5], k = 1, candidates = 1 – Returns 5 because there is only one worker.

2. costs = [10, 10, 10, 10], k = 2, candidates = 2 – Returns 20 because the two workers with the smallest original indexes are selected.

3. costs = [1, 2, 4, 1], k = 3, candidates = 3 – Returns 4 because the three cheapest workers are hired.

4. candidates is larger than half the number of workers – The condition i <= j prevents the same worker from being added to both heaps.