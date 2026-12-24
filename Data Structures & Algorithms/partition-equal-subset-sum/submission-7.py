class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 == 1:
            return False
        
        freq = {}

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)

        dp = [[0, {}]  for i in range(total//2+ 1)]
        dp[0][0] = 1

        for i in range(1, total//2 + 1):
            #print(i)
            for num in nums:
                if i - num >= 0 and freq[num] > dp[i - num][1].get(num, 0) and dp[i-num][0]:
                    dp[i][0] = dp[i - num][0]
                    dp[i][1] = dp[i-num][1].copy()
                    dp[i][1][num] = 1 + dp[i][1].get(num, 0)
                    #print(dp)
                    break
                    
        print(dp)
        #print(dp)
        return bool(dp[total//2][0])