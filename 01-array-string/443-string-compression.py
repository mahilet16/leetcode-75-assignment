class Solution(object):
    def compress(self, chars):
        count=1
        combined=[]
        
        for i in range(len(chars)):
            
            if i<len(chars)-1 and chars[i] == chars[i+1]:
                count+=1
            else:
                combined.append(chars[i])
                if count>1:
                    combined.extend(str(count))
                count=1
        for i in range(len(combined)):
            chars[i]=combined[i]
        
            
        return len(combined)



            
solution = Solution()
chars = ["a", "a", "a", "b", "b", "c", "c", "c"]
result = solution.compress(chars)

print( result)
