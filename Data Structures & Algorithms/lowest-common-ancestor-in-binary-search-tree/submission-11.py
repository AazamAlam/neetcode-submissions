# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(root, p, q):
            if not root:
                return (0, 0, None)
            
            p1, q1, LCA1 = dfs(root.left, p, q)
            p2, q2, LCA2 = dfs(root.right, p, q)

            if LCA1:
                return (1,1, LCA1)
            elif LCA2:
                return (1,1, LCA2)
            
            pfound = (root == p) or p1 or p2
            qfound = (root == q) or q1 or q2
            
            LCA = root if pfound and qfound else None

            return (pfound, qfound, LCA)
        return dfs(root, p, q)[2]