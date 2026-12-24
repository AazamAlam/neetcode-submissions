# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        #try finding p and q in same root, if it exists that is a common ancestor
        
        def helper(root, p, q): #checks if p and q exists inside this subtree (dfs style)
            # [pfound, qfound, lca]
            if not root:
                return (0, 0, None)
            
            (pfoundl, qfoundl, lca1) = helper(root.left, p, q)
            (pfoundr, qfoundr, lca2) = helper(root.right, p, q)
            
            if lca1:
                return (1,1, lca1)
            if lca2:
                return (1,1, lca2)
            
            #check whether p or q were found in this subtree (including root)
            pfound = pfoundl or pfoundr or root.val == p.val
            qfound = qfoundl or qfoundr or root.val == q.val
            lca = root if (pfound and qfound) else None
            
            return (pfound, qfound, lca)
        
        return helper(root, p, q)[2]
        

            

            
            
