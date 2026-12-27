# LeetCode 735 – Asteroid Collision

Difficulty: Medium

Topic: Stack

## Description

I used a list as a stack to solve the problem. I looped through each asteroid and added it to the stack when there was no possible collision.

When the last asteroid in the stack was moving right and the current asteroid was moving left, I checked their sizes to determine what happened.

- If the previous asteroid was smaller, I removed it using pop() and continued checking the current asteroid against the next asteroid in the stack.
- If both asteroids had equal sizes, I removed the previous asteroid because both were destroyed.
- If the previous asteroid was larger, the current asteroid was destroyed.

I used a while loop because one asteroid can collide with multiple asteroids before the collision process is finished.

## Example

Input: [1, 2, -5]

Output: [-5]

Explanation:

First, 1 and 2 are added to the stack.

When -5 arrives, it collides with 2. Since 5 is larger than 2, I remove 2.

Then -5 collides with 1. Since 5 is larger than 1, I remove 1.

The stack becomes empty, so -5 is added.

The final result is [-5].

## Analysis

Time Complexity:

- Looping through the input array takes O(n).
- Each asteroid is added to the stack at most once, taking O(1) per append.
- Each asteroid can be removed from the stack at most once, taking O(1) per pop.
- Although the while loop can run several times for one asteroid, the total number of removals across the algorithm cannot exceed n.

Total Time Complexity: O(n)

Space Complexity:

- The result stack stores the remaining asteroids.
- In the worst case, all asteroids are added to the stack.

Total Space Complexity: O(n)

## Edge Cases

- Empty input: Return an empty list.
- All asteroids moving in the same direction: No collisions occur.
- Asteroids with different sizes: The smaller asteroid is destroyed.
- Asteroids with equal sizes moving toward each other: Both are destroyed.
- One asteroid colliding with multiple previous asteroids: Continue checking until it is destroyed or no more collisions are possible.