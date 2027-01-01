class Solution(object):
    def uniqueOccurrences(self, arr):
        unique={}
        for i in range(len(arr)):
            if arr[i] in unique:
                unique[arr[i]]+=1
            else:
                unique[arr[i]]=1
        seen=[]
        for i in unique:
            if unique[i] in seen:
                return False
            seen.append(unique[i])
        return True

            

        