# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #implement a DFS approach, no need for a priority queue
        # height of a node is 1 + maximum of the height of the children
        if root is None:
            return True

        def helper(root):
            if root is None:
                return -1
            
            return 1 + max(helper(root.left), helper(root.right))

        left_height = helper(root.left)
        right_height = helper(root.right)

        if abs(left_height - right_height) > 1:
            return False
        else:
            return self.isBalanced(root.left) and self.isBalanced(root.right)

    #O(nlogn)