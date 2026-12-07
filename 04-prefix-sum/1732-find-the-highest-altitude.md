# 1732. Find the Highest Altitude

Difficulty: Easy  
Topic: Prefix Sum

## 1. Description

In this problem, we start at altitude 0 and use the given `gain` array to find the highest altitude reached.

- I initialized `altitude = 0` and `highest_altitude = 0`.
- I used a for loop to go through the gain values.
- I added each value to the current altitude.
- If the current altitude was greater than the highest altitude, I updated it.
- Finally, I returned the highest altitude.

## 2. Example

**Input:** `gain = [-5,1,5,0,-7]`

- Start at 0.
- After -5: altitude = -5.
- After 1: altitude = -4.
- After 5: altitude = 1.
- After 0: altitude = 1.
- After -7: altitude = -6.

**Output:** `1`

## 3. Analysis

### Complexity Analysis

- Initializing two variables: O(1)
- Looping through the array: O(n)
- Adding and comparing values in each iteration: O(1)

**Total Time Complexity:**

O(1) + O(n) = **O(n)**

**Space Complexity:**

O(1) because only two variables are used.

## 4. Edge Cases

1. All gain values are negative.
2. All gain values are positive.
3. The highest altitude is the starting altitude, 0.
4. The array contains zeros.
5. The array has only one element.