
class Solution(object):
    def gcdOfStrings(self, str1, str2):
        
        if str1 + str2 != str2 + str1:
            return ""
        else:
            a=len(str1)
            b=len(str2)
            while b!=0:
                a,b=b,a%b
                gcd=a
            return str2[:gcd]
solution=Solution()
print(solution.gcdOfStrings("ababab","abab"))