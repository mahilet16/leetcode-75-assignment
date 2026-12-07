class Solution(object):
    def findDifference(self, nums1, nums2):
        nums1=set(nums1)
        nums2=set(nums2)
        diff1=[]
        diff2=[]
        for num in nums1:
            if num not in nums2:
                diff1.append(num)
        for num in nums2:
            if num not in nums1:
                diff2.append(num)
        return [diff1,diff2]
solution=Solution()
print(solution.findDifference([1,2,3],[2,4,5]))