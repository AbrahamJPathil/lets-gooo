class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxVol = 0
        for i in range(len(heights)):
            for j in range(len(heights)):
                width = j - i
                height = min(heights[i],heights[j])
                maxVol = max(maxVol,width*height)
        
        return maxVol
        