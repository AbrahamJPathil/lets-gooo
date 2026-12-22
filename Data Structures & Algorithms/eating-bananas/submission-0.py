class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if(h <= len(piles)):
            return max(piles)
        else:
            piles.sort()
            for n in piles:
                if n * h >= sum(piles):
                    return n

        