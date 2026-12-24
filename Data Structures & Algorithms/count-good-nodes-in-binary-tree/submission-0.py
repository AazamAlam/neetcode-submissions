# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #pass the maximum, and the count of nodes adds up
        def helper(root, maximum): #DFS
            if root is None:
                return 0
            total = 0
            if root.val >= maximum:
                total += 1
                maximum = root.val
            
            total += helper(root.left, maximum)
            total += helper(root.right, maximum)
            
            return total
        
        return helper(root, root.val)