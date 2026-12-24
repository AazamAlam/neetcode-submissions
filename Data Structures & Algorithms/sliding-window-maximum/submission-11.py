class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        output = []
        for r, num in enumerate(nums):
            while q and q[0][0] < r - k + 1: # out of bounds
                q.popleft()
            while q and q[-1][1] < num: #remove from the left (invariant is that the q is in decreasing order)
                q.pop()
            q.append((r, num))
            
            if r >= k - 1:
                output.append(q[0][1])
        
        return output
