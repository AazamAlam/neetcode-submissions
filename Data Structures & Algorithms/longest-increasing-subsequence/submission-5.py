class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        maximum = 1

        for i in range(1, len(nums)):

            for j in range(i - 1, -1, -1):
                if nums[j] < nums[i]:
                    #don't stop at the first smallest, look at all of them
                    dp[i] = max(1 + dp[j], dp[i]) #part of the increasing subsequence
                    #print(i, j)

            maximum = max(dp[i], maximum)
        
        #print(dp)
        return maximum

