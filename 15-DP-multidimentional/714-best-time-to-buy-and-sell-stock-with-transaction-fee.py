class Solution(object):
    def maxProfit(self, prices, fee):
        cash = 0
        hold = -prices[0]

        for price in prices:
            prev_cash = cash

            cash = max(cash, hold + price - fee)
            hold = max(hold, prev_cash - price)

        return cash