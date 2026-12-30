class Solution(object):
    def combinationSum3(self, k, n):
        result = []

        def backtrack(start, combination, total):
            if len(combination) == k:
                if total == n:
                    result.append(combination[:])
                return

            for num in range(start, 10):
                if total + num > n:
                    break

                combination.append(num)

                backtrack(num + 1, combination, total + num)

                combination.pop()

        backtrack(1, [], 0)

        return result