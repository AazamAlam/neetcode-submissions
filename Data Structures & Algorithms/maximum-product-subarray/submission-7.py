class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        #must seperately track minimum and maximum due to the negation property
        dp1 = [0] * len(nums) #tracks the maximum subarray products ending at index i
        dp2 = [0] * len(nums) #tracks minimum subarray products ending at i

        dp1[0] = dp2[0] = nums[0]
        maximum = nums[0]

        for i in range(1, len(nums)):
            dp1[i] = max(dp1[i-1] * nums[i], dp2[i-1] * nums[i], nums[i])
            dp2[i] = min(dp1[i-1] * nums[i], dp2[i-1] * nums[i], nums[i])
            maximum = max(maximum, dp1[i])
        
        #print(dp1)
        #print(dp2)
        return maximum