Difficulty: Medium

Topic: Dynamic Programming

## Description

I used two variables, cash and hold, to keep track of the maximum profit I can make.

The cash variable stores the maximum profit when I do not currently own a stock, while hold stores the maximum profit when I currently own a stock.

For each price, I first save the previous cash value in prev_cash. Then I calculate two possibilities. For cash, I either keep the previous profit or sell the stock and subtract the transaction fee. For hold, I either keep the stock I already own or buy a new stock using the previous cash value.

I use max() to choose the better option in each case. After processing all prices, I return cash as the maximum profit.

## Example

Input: prices = [1, 3, 2, 8, 4, 9], fee = 2

Output: 8

Explanation:

- Buy at price 1.
- Sell at price 8 and pay a fee of 2. Profit = 8 - 1 - 2 = 5.
- Buy at price 4.
- Sell at price 9 and pay a fee of 2. Profit = 9 - 4 - 2 = 3.

Total profit = 5 + 3 = 8.

## Analysis

- Initializing cash and hold takes O(1) time and O(1) space.
- The for loop processes each price once, so it takes O(n) time.
- Saving prev_cash, calculating the two maximum values, and updating the variables take O(1) time per iteration.
- Returning cash takes O(1) time.

Total Time Complexity: O(n)

Total Space Complexity: O(1), because I only use a fixed number of variables regardless of the number of prices.

## Edge Cases

- If there is only one price, no transaction can be completed, so the profit is 0.
- If prices keep decreasing, it is better not to buy or sell, so the profit is 0.
- If the transaction fee is high, the algorithm avoids transactions that would not produce a profit.
- If there are multiple profitable opportunities, the algorithm calculates the maximum total profit.