# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findHeight(self,root):
        if(root == None):
            return 0
        else:
            return 1 + max(self.findHeight(root.left), self.findHeight(root.right))
    
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        qu = deque()
        qu.append(root)
        while(qu):
            currNode = qu.popleft()
            res = max(res,self.findHeight(currNode.left)+self.findHeight(currNode.right))
            if(currNode.left):
                qu.append(currNode.left)
            if(currNode.right):
                qu.append(currNode.right)
        
        return res

        