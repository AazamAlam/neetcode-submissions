class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #A brute force solution would have a check of each speed from 1 to max bananas, and see if the resulting time is less than h, O(max(piles) * len(piles))
        left = 1
        right = max(piles)
        ans = 0

        while left <= right:
            mid = (left + right) // 2
            # mid = speed tested
            
            time = 0;
            for pile in piles:
                if pile % mid != 0:
                    time += (pile // mid + 1)
                else:
                    time += (pile // mid)
        
            if time <= h:
                right = mid - 1
                ans = mid
            elif time > h:
                left = mid + 1
        
        return ans
            