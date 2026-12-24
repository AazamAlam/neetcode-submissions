# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return float('inf')
            minimum = float('inf')
            pred = findpredecessor(root)
            suc = findsucessor(root)
            if pred is not None:
                minimum = min(abs(root.val - pred), minimum)
            if suc is not None:
                minimum = min(abs(root.val - suc), minimum)
            print(minimum)
            return min(minimum, dfs(root.left), dfs(root.right))

        def findpredecessor(root):
            if root is None:
                return None
            
            if root.left is None:
                return None
            
            curr = root.left;

            while curr.right:
                curr = curr.right
            
            return curr.val
                

        def findsucessor(root):
            if root is None:
                return None
            
            if root.right is None:
                return None
            
            curr = root.right;

            while curr.left:
                curr = curr.left
            
            return curr.val
        
        return dfs(root)