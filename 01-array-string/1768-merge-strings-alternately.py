class Solution(object):
    def mergeAlternately(self, word1, word2):
        pointer1=0
        pointer2=0
        if len(word1)>len(word2):
            largest=word1
            lowest=word2
        else:
            largest=word2
            lowest=word1
        merged=[]
        for i in range(len(lowest)):
            merged.append(word1[pointer1])
            merged.append(word2[pointer2])
            pointer1+=1
            pointer2+=1
        diff=len(largest)-len(lowest)
        last=len(lowest)
        for i in range(diff):
            merged.append(largest[last])
            last+=1
        return "".join(merged)



solution=Solution()
print(solution.mergeAlternately("abc","wxyz"))

          