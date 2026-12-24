# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def helper(root, k, offset):
            if root is None:
                return (0, -1)
            left = helper(root.left, k, offset)
            if left[1] != -1:
                return left
            if left[0] + 1 + offset == k:
                return (0, root.val)
            right = helper(root.right, k, offset + left[0] + 1)
            if right[1] != -1:
                return right
            return (left[0] + right[0] + 1, -1)
        
        _, val = helper(root, k, 0)
        return val
