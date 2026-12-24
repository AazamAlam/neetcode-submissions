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
        def helper(root):
            if root is None:
                return 0
            
            right_height = helper(root.right)
            left_height = helper(root.left)
            print(left_height)

            if (right_height == -1 or left_height == -1):
                return -1

            if abs(right_height - left_height) > 1:
                print("Wow")
                return -1
            
            return 1 + max(right_height, left_height)
        
        return helper(root) > -1