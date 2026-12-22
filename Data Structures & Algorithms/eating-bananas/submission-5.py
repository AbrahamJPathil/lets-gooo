class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)

        res = float("inf")

        while(l <= r):
            mid = int((l+r)/2)
            currTime = 0
            for n in piles:
                currTime += math.ceil(n/mid)
            if currTime <= h:
                res = min(res,mid)
                r = mid - 1
            else:
                l = mid + 1
        
        return res