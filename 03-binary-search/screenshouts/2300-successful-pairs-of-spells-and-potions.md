# 2300. Successful Pairs of Spells and Potions

Difficulty: Medium  
Topic: Array / Sorting / Binary Search

## 1. Description

In this problem, we are given two arrays, `spells` and `potions`, and a number called `success`. We have to count how many potions can form a successful pair with each spell.

- First, I sorted the potions in ascending order.
- I created an empty list called `count` to store the answers.
- I used a for loop to check each spell.
- For each spell, I calculated the minimum potion strength needed using ceiling division.
- I initialized `left` and `right` for binary search.
- I used binary search to find the first potion that is strong enough.
- If the middle potion is too weak, I move `left` forward. Otherwise, I move `right` backward to search for an earlier successful potion.
- After finding the first successful potion, I counted the remaining potions and added the result to `count`.
- Finally, I returned the list.

## 2. Example

Input:

`spells = [5,1,3]`

`potions = [1,2,3,4,5]`

`success = 7`

- For spell 5, potions 2, 3, 4, and 5 are successful. Count = 4.
- For spell 1, no potion is strong enough. Count = 0.
- For spell 3, potions 3, 4, and 5 are successful. Count = 3.

Output: `[4,0,3]`

## 3. Analysis

### Complexity Analysis

**Time Complexity: O(m log m + n log m)**

Let `n` be the number of spells and `m` be the number of potions.

- Sorting the potions takes O(m log m).
- The for loop visits every spell: O(n).
- Binary search takes O(log m) for each spell.
- Since binary search runs for every spell, the total is O(n log m).
- Adding each answer to the result list takes O(1), repeated n times: O(n).

Therefore:

O(m log m) + O(n) + O(n log m) = **O(m log m + n log m)**.

**Space Complexity: O(n + m)**

- The result list stores n answers: O(n).
- Sorting may use O(m) auxiliary space in the worst case.

Therefore: **O(n + m)** worst-case auxiliary space.

## 4. Edge Cases

1. No potion is strong enough.
2. All potions are successful.
3. Only one potion is available.
4. The spell and potion exactly reach the success value.
5. Different spells require different minimum potion strengths.
6. The potions are already sorted.