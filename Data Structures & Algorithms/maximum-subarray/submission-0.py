class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l = 0
        r = 0
        curr = nums[0]
        maximum = curr
        while r < len(nums) - 1:
            if curr < 0:
                r += 1
                l = r
                curr = nums[l]
            else:
                r += 1
                curr += nums[r]
            maximum = max(maximum, curr)
        
        return maximum
