class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        dp = [[float("inf")] * len(coins) for _ in range(amount + 1)]

        #set up the left row and the top column
        dp[0] = [0] * len(coins) #no coins needed to make zero change
        for i in range(coins[0], amount + 1, coins[0]):
            dp[i][0] = 1 + dp[i - coins[0]][0]

        for i in range(1, amount + 1):
            for j in range(1, len(coins)):
                if (i - coins[j] >= 0):
                    dp[i][j] = min(1 + dp[i - coins[j]][j], dp[i][j - 1])
                else:
                    dp[i][j] = dp[i][j-1]
                print(dp[i][j])
        
        #print(dp)

        if (dp[amount][len(coins) - 1] == float('inf')):
            return -1
        
        return dp[amount][len(coins) - 1]