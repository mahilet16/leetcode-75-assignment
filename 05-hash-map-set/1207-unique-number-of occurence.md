# LeetCode 1207 – Unique Number of Occurrences

Difficulty: Easy

Topic: Hashing

## Description

I used a dictionary to count how many times each number appears in the array.

I first looped through the array and stored each number as a key in the dictionary and its occurrence count as the value.

After counting all the numbers, I created a list called seen to keep track of the occurrence counts I had already checked.

I then looped through the dictionary and checked whether each occurrence count was already in the seen list. If it was already there, I returned False because two different numbers have the same occurrence count.

Otherwise, I added the occurrence count to seen. If all counts were different, I returned True.

## Example

Input:
arr = [1, 2, 2, 1, 1, 3]

Output:
True

Explanation:

1 appears 3 times.

2 appears 2 times.

3 appears 1 time.

Since all occurrence counts are different, the output is True.

## Analysis

Time Complexity:

- Creating the dictionary takes O(1).
- The first loop visits all n elements and updates their counts. Each dictionary operation takes O(1) on average, so this loop takes O(n).
- Creating the seen list takes O(1).
- The second loop visits u unique numbers.
- Checking whether a count exists in seen takes O(u) in the worst case because seen is a list.
- Appending a count to seen takes O(1).
- Therefore, the second loop takes O(u²) in the worst case.

Total Time Complexity: O(n + u²), where n is the number of elements and u is the number of unique numbers. In the worst case, this is O(n²).

Space Complexity:

- The dictionary stores u unique numbers, taking O(u).
- The seen list stores at most u occurrence counts, taking O(u).

Total Space Complexity: O(u).

## Edge Cases

- If the array is empty, return True because there are no repeated occurrence counts.
- If every number appears once, return False when the array contains more than one element.
- If two different numbers have the same occurrence count, return False.
- If every number has a different occurrence count, return True.