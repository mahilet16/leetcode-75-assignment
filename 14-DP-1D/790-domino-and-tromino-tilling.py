class Solution(object):
    def numTilings(self, n):
        if n == 1:
            return 1

        if n == 2:
            return 2

        first = 1
        second = 1
        third = 2

        for i in range(3, n + 1):
            total = 2 * third + first

            first = second
            second = third
            third = total

        return third % (10**9 + 7)