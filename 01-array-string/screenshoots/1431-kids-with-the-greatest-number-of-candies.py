class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        greatest=0
        
        for i in candies:
            if i>greatest:
                greatest=i
        for i in range(len(candies)):
            if candies[i]+extraCandies>=greatest:
                candies[i]=True
            else:
                candies[i]=False
            
        return candies
solution=Solution()
print(solution.kidsWithCandies([2,3,5,1,3],3))