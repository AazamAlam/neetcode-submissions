class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1] * (amount + 1)
        dp[0] = 0

        
        for i in range(1, amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    temp = dp[i - coin]
                    
                    if temp != -1:
                        #consider minimum number of coins to not overwrite a better case
                        dp[i] = min(dp[i], temp + 1) if dp[i] != -1 else temp + 1
        
        return dp[amount]
            
        