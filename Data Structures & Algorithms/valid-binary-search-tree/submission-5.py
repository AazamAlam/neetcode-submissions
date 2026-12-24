# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#DFS type solution
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def helper(root, lower, upper):
            if not root:
                return True
            
            if root.val <= lower or root.val >= upper:
                return False
            
            left = helper(root.left, lower, root.val)
            right = helper(root.right, root.val, upper)
            
            return left and right
        
        return helper(root, float('-inf'), float('inf'))

        