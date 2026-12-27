Difficulty: Medium

Topic: Dynamic Programming

## Description

I used two variables, first and second, to keep track of the maximum money I can collect without robbing two neighboring houses.

For each house, I calculate two choices. The first choice is to rob the current house by adding its money to first. The second choice is to skip the current house and keep the amount stored in second.

I use the max() function to choose the larger amount. After that, I update first with the previous value of second and second with total. I repeat this process for every house and finally return second.

## Example

Input: nums = [2, 7, 9, 3, 1]

Output: 12

Explanation:

- Rob house 0 and collect 2.
- Skip house 1.
- Rob house 2 and collect 9.
- Skip house 3.
- Rob house 4 and collect 1.

Total money = 2 + 9 + 1 = 12.

## Analysis

- Initializing first and second takes O(1) time and O(1) space.
- The for loop processes each house once, so it takes O(n) time.
- Inside the loop, addition, max(), and variable updates each take O(1) time.
- Returning second takes O(1) time.

Total Time Complexity: O(n)

Total Space Complexity: O(1), because I only use three variables regardless of the number of houses.

## Edge Cases

- If there is only one house, return the money in that house.
- If there are two houses, return the larger amount.
- If all houses contain the same amount, the algorithm chooses a combination that does not include neighboring houses.
- If the list is empty, the result is 0.