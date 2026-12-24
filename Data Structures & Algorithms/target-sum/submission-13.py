class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = 0
        for i in range(len(nums)):
            total += abs(nums[i])
        if abs(target) > total:
            return 0

        n = 2 * total + 1
        dp = [[0] * len(nums) for _ in range(n)]

        dp[total + nums[0]][0] = 1
        dp[total - nums[0]][0] += 1

        for j in range(1, len(nums)):
            for i in range(0, n):
                #print(i, j)
                if (0 <= i - nums[j]< n):
                    dp[i][j] = dp[i - nums[j]][j - 1]
                if (0 <= i + nums[j]< n):
                    dp[i][j] += dp[i + nums[j]][j - 1] 
        #print(dp)
    
        return dp[target + total][len(nums) - 1]