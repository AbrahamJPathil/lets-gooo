# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        def dfs(root):
            if not root:
                return 0
            


            left_ht = dfs(root.left)
            right_ht = dfs(root.right)
            self.res = max(self.res,left_ht + right_ht)
            return 1 + max(left_ht,right_ht)
        

        dfs(root)
        return self.res