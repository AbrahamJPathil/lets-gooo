import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        numRange = []
        piles.sort()
        for i in range(1,piles[-1]+1):
            numRange.append(i)
        

        start = 0
        end = len(numRange) - 1
        currVal = float("inf")
        while(start <= end):
            mid = int((start + end)/2)
            currRate = numRange[mid]
            currTime = 0
            for n in piles:
                if(currRate > n):
                    currTime += 1
                else:
                    currTime += math.ceil(n/currRate)
            
            if currTime <= h:
                currVal = min(currVal, currRate)
                end = mid - 1
            elif currTime > h:
                start = mid + 1
            else:
                end = mid - 1
        
        return currVal




