class Solution(object):
    def findMaxAverage(self, nums, k):
        summ=sum(nums[:k])
        max_sum=summ
        for i in range(k,len(nums)):
            summ+=nums[i] - nums[i-k]
            max_sum=max(max_sum,summ)
        return float(max_sum)/k
solution=Solution()
print(solution.findMaxAverage([1,12,-5,-6,50,3],4))