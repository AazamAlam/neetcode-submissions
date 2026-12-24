# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        arr = []

        arr.append(root)
        print(arr)
        result = []

        while (arr):
            result.append([])
            for node in arr:
                result[-1].append(node.val)
            temp = []
            while (arr):
                node = arr.pop(0)
                if node.left:
                    temp.append(node.left)
                if node.right:
                    temp.append(node.right)
            arr = temp
        

        return result