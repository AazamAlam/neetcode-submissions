class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        #dp[i][j] = dp[i - coin[j]][j] + dp[i][j - 1]
        coins.sort()
        dp = [[0] * len(coins) for _ in range(amount + 1)]
        
        #initialize right column and top row
        dp[0] = [1] * len(coins)
        for i in range(coins[0], amount + 1, coins[0]):
            dp[i][0] = 1

        for i in range(1, amount + 1):
            for j in range(1, len(coins)):
                dp[i][j] = dp[i][j - 1]
                if i - coins[j] >= 0:
                    dp[i][j] += dp[i - coins[j]][j]
    
        #print(dp)
        return dp[amount][len(coins) - 1]
                
