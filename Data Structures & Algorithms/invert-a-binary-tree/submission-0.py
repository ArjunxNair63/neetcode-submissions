# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
             return None
       #Swapping algorithm
        root.left, root.right = root.right, root.left
        #Recursion 
        self.invertTree(root.left)
        self.invertTree(root.right)
        #Return 
        return root 
        
