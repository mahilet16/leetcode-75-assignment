Difficulty: Easy

Topic: Queue

## Description

I used a list called queue to store the times when requests arrive.

In the __init__ method, I initialized an empty queue.

In the ping method, I first added the current request time t to the queue using append(). Then I used a while loop to check whether the oldest request was earlier than t - 3000. If it was, I removed it using pop(0) because it was outside the valid time range.

I repeated this process until all remaining requests were within the last 3000 milliseconds. Finally, I returned the length of the queue to get the number of recent requests.

## Example

Input: ping(1), ping(100), ping(3001), ping(3002)

Output: 1, 2, 3, 3

Explanation:

- At time 1, the queue is [1]. The result is 1.
- At time 100, the queue is [1, 100]. The result is 2.
- At time 3001, the queue is [1, 100, 3001]. The result is 3.
- At time 3002, the valid range is 2 to 3002. The request at time 1 is removed, leaving [100, 3001, 3002]. The result is 3.

## Analysis

- Initializing the empty queue takes O(1) time and O(1) space.
- Appending a request using append() takes O(1) time.
- The while loop checks and removes requests outside the valid time range. Each request is added once and removed at most once, so the total time spent on these operations across all calls is O(n).
- Removing an element using pop(0) takes O(n) time in the worst case because the remaining elements must shift.
- Returning len(self.queue) takes O(1) time.

Total Time Complexity: O(n) amortized per sequence of n requests, considering the list shifting caused by pop(0) can make the worst-case total O(n²).

Total Space Complexity: O(n), because the queue can store multiple request times.

## Edge Cases

- If the first request arrives, the queue contains only that request, so the result is 1.
- If several requests arrive within 3000 milliseconds, all of them remain in the queue.
- If a request is exactly 3000 milliseconds old, it is still included because the condition uses less than (<).
- If requests are older than 3000 milliseconds, the while loop removes them.