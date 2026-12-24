# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #merge height and isBalanced
        #convention height of leaf is 1 (otherwise, the sentinel would be -2)
        def dfs(root):
            if root is None:
                return 0
            
            left_height = dfs(root.left)
            right_height = dfs(root.right) #optimize by checking if it is already -1

            if (right_height == -1 or left_height == -1):
                return -1

            if abs(right_height - left_height) > 1:
                return -1
            
            return 1 + max(right_height, left_height)
        
        return dfs(root) > -1