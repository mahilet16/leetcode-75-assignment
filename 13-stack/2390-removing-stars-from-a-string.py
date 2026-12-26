class Solution(object):
    def removeStars(self, s):
        if s is None:
            return None
        removed=[]
        for i in s:
            if i!="*":
                removed.append(i)

            else:
                if removed:
                    removed.pop()
        return "".join(removed)




