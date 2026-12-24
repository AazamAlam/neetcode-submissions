# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = k
        answer = -1

        #this helper decrements the count in order to find the kth smallest
        def helper(root):
            nonlocal count, answer

            if not root:
                return
            
            helper(root.left)

            count -= 1
            if count == 0:
                answer = root.val
                print(root.val)
            
            helper(root.right)
        
        helper(root)
        return answer
            


            