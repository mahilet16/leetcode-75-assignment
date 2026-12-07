class Solution(object):
    def largestAltitude(self, gain):
        altitude=0
        highest_altitude=0
        for i in gain:
            altitude+=i
            if altitude>highest_altitude:
                highest_altitude=altitude
        return highest_altitude

solution=Solution()
print(solution.largestAltitude([-5,1,5,0,-7]))