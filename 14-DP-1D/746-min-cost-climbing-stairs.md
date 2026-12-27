Difficulty: Easy

Topic: Dynamic Programming

## Description

I used two variables, first and second, to keep track of the minimum cost needed to reach the previous two positions. For each position, I calculated the minimum cost of reaching it by taking either one step or two steps. I used the min() function to choose the cheaper option. After calculating the total, I updated the variables to continue with the next position. Finally, I returned second as the minimum cost to reach the top of the stairs.

## Example

Input: cost = [5, 20, 3, 10]

Output: 8

Explanation:

The cheapest way is to start at stair 0, pay 5, move two steps to stair 2, pay 3, and then move two steps to the top.

Total cost = 5 + 3 = 8.

## Analysis

- Initializing first and second takes O(1) time and O(1) space.
- The for loop runs n-1 times, where n is the length of the cost list.
- Each iteration performs two additions, one min() comparison, and two variable updates. These operations take O(1) time per iteration.
- Returning second takes O(1) time.

Total Time Complexity: O(n)

Total Space Complexity: O(1), because I only use three variables regardless of the input size.

## Edge Cases

- If the cost list has only two stairs, the minimum of the two costs is returned.
- If both starting stairs have the same cost, either starting option gives the same result.
- If one stair has a much higher cost than the others, the algorithm can choose the cheaper path by comparing the available options.