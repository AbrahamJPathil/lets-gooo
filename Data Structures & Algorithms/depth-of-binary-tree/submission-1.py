# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
     
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        

        qu = deque()
        qu.append(root)

        currLvl = 0
        while(qu):
            for i in range(len(qu)):
                currNode = qu.popleft()
                if(currNode.left):
                    qu.append(currNode.left)
                if(currNode.right):
                    qu.append(currNode.right)
            currLvl += 1
        
        return currLvl
