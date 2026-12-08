class Solution(object):
    def longestOnes(self, nums, k):
        left=0 
        zeros=0
        max_length=0
        for right in range(len(nums)):
            if nums[right]==0:
                zeros+=1
            if zeros>k:
                if nums[left]==0:
                    zeros-=1
                left+=1
            length=right-left+1
            max_length=max(max_length,length)
        return max_length

solution=Solution()
print(solution.longestOnes([1,1,1,0,0,0,1,1,1,1,0],2))