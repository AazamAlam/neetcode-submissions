# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, high):
            if not root:
                return 0
            newHigh = max(high, root.val) #passed to subtrees
            #print(high, newHigh)
            return int(root.val >= high) + dfs(root.left, newHigh) + dfs(root.right, newHigh)
        return dfs(root, -float('inf'))