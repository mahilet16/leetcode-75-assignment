class Solution(object):
    def maxOperations(self, nums, k):
       nums.sort()
       left=0
       right=len(nums)-1
       count=0
       while left<right:
        if nums[left]+nums[right]<k:
            left+=1
        elif nums[left]+nums[right]>k:
            right-=1
        else:
            count+=1
            left+=1
            right-=1
       return count
solution=Solution()
print(solution.maxOperations([1,2,3,4],5))