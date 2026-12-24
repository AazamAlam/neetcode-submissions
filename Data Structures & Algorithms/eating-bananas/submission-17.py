class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right:
            speed = (left + right)//2
            time = 0

            for pile in piles:
                time += math.ceil(pile/speed)

                if time > h:
                    left = speed + 1
            
            if time <= h:
                right = speed
        
        return left
            