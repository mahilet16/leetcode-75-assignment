
class Solution(object):
    def asteroidCollision(self, asteroids):
        result=[]
        for asteroid in asteroids:
            while result and result[-1]>0 and asteroid<0:
                if abs(asteroid)>result[-1]:
                    result.pop()
                    continue
                elif abs(asteroid)==result[-1]:
                    result.pop()
                break
            else:
                result.append(asteroid)
        return result


                

            
