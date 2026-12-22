# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        visited = set()
        qu = deque()

        
        visited.add(root)
        qu.append(root)

        while qu:
            currNode = qu.popleft()
            currLeft = None
            currRight = None
            if(not currNode):
                break
            if currNode.left and currNode.left not in visited:
                visited.add(currNode.left)
                qu.append(currNode.left)
                currLeft = currNode.left
            if currNode.right and currNode.right not in visited:
                visited.add(currNode.right)
                qu.append(currNode.right)
                currRight = currNode.right
            
            if(currRight):
                currNode.left = currRight
            if(currLeft):
                currNode.right = currLeft
        return root    



