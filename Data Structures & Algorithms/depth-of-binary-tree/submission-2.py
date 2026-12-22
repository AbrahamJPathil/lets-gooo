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
        st = [[root,1]]

        currLen = 1

        while(st):
            currNode,depth = st.pop()
            
            if currNode:
                currLen = max(currLen,depth)
                st.append([currNode.left,depth+1])
                st.append([currNode.right,depth+1])
        
        return currLen
