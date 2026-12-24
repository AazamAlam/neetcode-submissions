class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        best = math.inf

        while (l <= r):
            speed = (l + r) // 2

            total = 0
            
            for pile in piles:
                total += math.ceil(pile / speed)

            if total > h:
                l = speed + 1
            else:
                best = min(speed, best)
                r = speed - 1
        
        return best