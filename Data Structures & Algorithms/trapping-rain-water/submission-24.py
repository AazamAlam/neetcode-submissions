class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        total = 0


        while (l < r):
            shortbar = min(height[l], height[r])

            if height[l] <= height[r]:
                while l < r and height[l] <= height[r]:
                    if height[l] > shortbar:
                        shortbar = height[l]
                    total += shortbar - min(shortbar, height[l])
                    l += 1
            
            else: 
                while l < r and height[r] < height[l]:
                    if height[r] > shortbar:
                        shortbar = height[r]
                    total += shortbar - min(shortbar, height[r])
                    r -= 1

        return total