class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if stones is None:
            return None
        
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while(len(stones) > 1):
            y = heapq.heappop(stones) #-6
            x = heapq.heappop(stones) #-4

            heapq.heappush(stones, y - x) #-6--4 = -2
        
        return - heapq.heappop(stones)