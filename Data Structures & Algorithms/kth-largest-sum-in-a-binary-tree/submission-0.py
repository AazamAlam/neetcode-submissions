# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        
        q = deque()
        q.append(root)
        maximums = []

        while q:
            qLen = len(q)

            total = 0
            for i in range(qLen):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                total += node.val
            
            #heapq.heappush(maximums, - total)
            maximums.append(total)
        
        print(maximums)
        
        if k - 1 >= len(maximums):
            return -1
        
        #for _ in range(k - 1):
            #heapq.heappop(maximums)
        #return - heapq.heappop(maximums)

        maximums.sort(reverse = True)
        return maximums[k - 1]
        