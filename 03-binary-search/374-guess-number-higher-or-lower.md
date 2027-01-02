Difficulty: Easy

Topic: Binary Search

## Description
I used binary search to find the hidden number between 1 and n. I started with left = 1 and right = n, then calculated the middle value. I passed mid to the guess() API to check whether my guess was higher, lower, or correct.

- If the result was -1, I moved the right boundary to mid - 1.
- If the result was 1, I moved the left boundary to mid + 1.
- Otherwise, I returned mid because I found the hidden number.

I repeated this process while left was less than or equal to right.

## Example
Input: n = 10, picked number = 6

- First guess: mid = 5. The API returns 1, so I move left to 6.
- Second guess: mid = 8. The API returns -1, so I move right to 7.
- Third guess: mid = 6. The API returns 0, so I return 6.

Output: 6

## Analysis

- Initializing left and right takes O(1).
- Calculating mid takes O(1) per iteration.
- Calling guess(mid) takes O(1) per iteration.
- Updating the boundaries takes O(1) per iteration.
- Binary search reduces the search range by half each time, so it takes O(log n) iterations.

Total Time Complexity: O(log n)

Space Complexity: O(1), because I only used a fixed number of variables.

## Edge Cases

- If n = 1, the answer must be 1.
- If the hidden number is 1, the search moves toward the left boundary.
- If the hidden number is n, the search moves toward the right boundary.
- If the hidden number is in the middle, it can be found immediately.