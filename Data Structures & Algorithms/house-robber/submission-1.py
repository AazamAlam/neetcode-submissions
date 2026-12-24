class Solution:
    def rob(self, nums: List[int]) -> int:
        
        dp = [0] * len(nums)

        dp[0] = nums[0]
        if len(nums) == 1:
            return dp[0]
        
        dp[1] = max(nums[0], nums[1])
        if len(nums) == 2:
            return dp[1]
        
       
        dp[2] = max(nums[0] + nums[2], nums[1])

        for i in range(3, len(nums)):
            dp[i] = max(nums[i] + dp[i - 2], nums[i - 1] + dp[i - 3])

        print(dp)
        return dp[len(nums) - 1]