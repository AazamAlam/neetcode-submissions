class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        leftMax = height[l]
        rightMax = height[r]
        total = 0
        

        while (l <= r): #
            if leftMax <= rightMax:
                #print(f"L {leftMax}")
                leftMax = max(height[l], leftMax)
                total += leftMax - height[l]
                l += 1
            else: 
                print(rightMax)
                rightMax = max(height[r], rightMax)
                total += rightMax - height[r]
                r -= 1


        return total