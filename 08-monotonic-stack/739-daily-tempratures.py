class Solution(object):
    def dailyTemperatures(self, temperatures):
        answer=[0]* len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            
            while stack and temperatures[i]>temperatures[stack[-1]]:
                previous=stack.pop()
                answer[previous]=i-previous
            stack.append(i)
        return answer
            
solution=Solution()
print(solution.dailyTemperatures([73,74,75,71,69,72,76,73]))