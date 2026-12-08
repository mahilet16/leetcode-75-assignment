class Solution(object):
    def productExceptSelf(self, nums):
        list=[1]*len(nums)
        prifix=1
        suffix=1
        

        for i in  range(len(nums)):
            list[i]=prifix
            prifix*=nums[i]
        for j in range(len(nums)-1,-1,-1):
            list[j]*=suffix
            suffix*=nums[j]
        return list

solution=Solution()
print(solution.productExceptSelf([1,2,3,4]))