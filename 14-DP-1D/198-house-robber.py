class Solution(object):
    def rob(self, nums):
        first = 0
        second = 0

        for num in nums:
            total = max(first + num, second)

            first = second
            second = total

        return second