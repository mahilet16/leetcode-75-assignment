class Solution(object):
    def reverseWords(self, s):
        
        word=s.split()
        first=0
        last=len(word) -1
        while first<last:
            word[first],word[last]= word[last],word[first]
            first+=1
            last-=1
        return  " ".join(word)

solution=Solution()
print(solution.reverseWords("hi i am mahilet"))