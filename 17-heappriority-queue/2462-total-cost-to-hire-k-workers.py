import heapq

class Solution(object):
    def totalCost(self, costs, k, candidates):
        left = []
        right = []

        i = 0
        j = len(costs) - 1

        for _ in range(candidates):
            if i <= j:
                heapq.heappush(left, (costs[i], i))
                i += 1

        for _ in range(candidates):
            if i <= j:
                heapq.heappush(right, (costs[j], j))
                j -= 1

        total = 0

        for _ in range(k):
            if not right or (left and left[0] <= right[0]):
                cost, index = heapq.heappop(left)
                total += cost

                if i <= j:
                    heapq.heappush(left, (costs[i], i))
                    i += 1
            else:
                cost, index = heapq.heappop(right)
                total += cost

                if i <= j:
                    heapq.heappush(right, (costs[j], j))
                    j -= 1

        return total