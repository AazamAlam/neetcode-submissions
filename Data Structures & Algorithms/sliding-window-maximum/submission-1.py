class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        r = k - 1

        group = []
        for i, num in enumerate(nums[:k]):
            heapq.heappush(group, (-num, i))
        
        res = []

        while r < len(nums):
            while not (l <= group[0][1] <= r): #index of maxima doesn't fall in window (stale)
                largest, index = heapq.heappop(group)
            res.append(group[0][0])
            #print(l, r, res[-1])
            l, r = l + 1, r + 1
            if r < len(nums):
                heapq.heappush(group, (-nums[r], r))

        return [-i for i in res]

        
        
