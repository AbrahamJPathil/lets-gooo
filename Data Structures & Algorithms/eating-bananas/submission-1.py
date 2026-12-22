import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        totHours = sum(piles)
        piles.sort()
        minReq = math.ceil(totHours/h)
        found = False
        
        
        while(not found):
            hourReq = 0
            for n in piles:
                if(n < minReq):
                    hourReq += 1
                else:
                    hourReq += math.ceil(n/minReq)
            
            if(hourReq <= h):
                found = True
                break
            else:
                minReq += 1
        
        return minReq




