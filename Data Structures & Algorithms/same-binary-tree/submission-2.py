# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (not p and not q): #both does not exist then same
            return True

        if ((not p and q) or (p and not q)): #one does not exist then not same
            return False

        if (p.val != q.val): #checks value
            return False
        
        #current node checked, now checks left and right nodes
        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))