class Solution(object):
    def successfulPairs(self, spells, potions, success):
        potions.sort()
        
        count=[]
        for i in spells:
            left=0
            right=len(potions)

            average=(success+i-1)//i
            while left<right:
                mid=(right+left)//2
                
                if potions[mid]<average:
                    left=mid+1
                else:
                    right=mid

            count.append(len(potions)-left)   
        return count
solution=Solution()
print(solution.successfulPairs([3,4,5],[1,2,3,4,5,6,7],7))