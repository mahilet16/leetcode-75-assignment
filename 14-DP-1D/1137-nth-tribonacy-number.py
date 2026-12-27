class Solution(object):
    def tribonacci(self, n):
        if n==0:
            return 0
        if n==1:
            return 1
        first=0
        second=1
        third=1
        for i in range(3,n+1):
            total=first+second+third
            first=second
            second=third
            third=total
        return third