# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #check if root is none or subroot is none
        if not root:
            return False
        
        def helper(a, b): #dfs
            if not a and not b:
                return True
            
            if not a and b or a and not b:
                return False

            if a.val != b.val:
                return False
            
            return helper(a.left, b.left) and helper(a.right, b.right)
        
        if helper(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)