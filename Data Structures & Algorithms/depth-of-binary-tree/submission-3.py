# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
#pre-order traversal - dfs
class Solution:
     
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        

        qu = deque()
        st = [[root,1]]

        currLen = 1

        while(st):
            currNode,depth = st.pop()
            
            if currNode:    #this check ensures if none type is also in the stack, those are not considered further for children or for max depth, but also reduces the number of checks
                currLen = max(currLen,depth)
                st.append([currNode.left,depth+1])
                st.append([currNode.right,depth+1])
        
        return currLen
