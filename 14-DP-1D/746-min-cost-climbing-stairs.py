class Solution(object):
    def minCostClimbingStairs(self, cost):
        first = 0
        second = 0

        for i in range(2, len(cost) + 1):
            total = min(first + cost[i-2], second + cost[i-1])

            first = second
            second = total

        return second