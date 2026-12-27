# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #return false if it is not height balanced. A non height balanced has a condition of having a difference in height greater than 1. 
        #returning the height
        def dfs(curr):
            if not curr:
                return 0
            
            left = dfs(curr.left)
            right = dfs(curr.right)
            if left == -1 or right == -1:
                return -1
            res = left - right
            if res <- 1 or res > 1:
                return -1
            return 1 + max(left, right)
        balance = dfs(root)
        if balance == -1:
            return False
        else:
            return True
            
            