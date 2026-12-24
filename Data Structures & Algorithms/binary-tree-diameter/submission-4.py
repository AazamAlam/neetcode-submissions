# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if (root is None):
            return 0
        left_diameter = self.diameterOfBinaryTree(root.left)
        right_diameter = self.diameterOfBinaryTree(root.right)
        
        if (root.left == None and root.right == None):
            chain = 0
        elif (root.left == None):
            chain = 1 + (self.maxDepth(root.right) - 1)
        elif (root.right == None):
            chain = 1 + (self.maxDepth(root.left) - 1)
        else:
            chain = 2 + (self.maxDepth(root.left) - 1) + (self.maxDepth(root.right) - 1)

        print(chain)

        return max(chain, left_diameter, right_diameter)
    
    def maxDepth(self, root):
        if root is None:
            return 0
        return 1 + max(self.maxDepth(root.right), self.maxDepth(root.left))
        