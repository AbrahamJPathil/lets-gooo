class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = []
        maxRight = []
        minVal = []
        storage = []

        for i in range(len(height)):
            if(i == 0):
                maxLeft.append(0)
            else:
                maxLeft.append(max(height[:i]))
        
        for j in range(len(height)-1,-1,-1):
            if(j == len(height) - 1):
                maxRight.append(0)
            else:
                maxRight.append(max(height[j+1:]))
        
        for i in range(len(height)):
            minVal.append( min(maxRight[i],maxLeft[i]))
            storage.append(minVal[i]-height[i])
        
        return sum(storage)
        