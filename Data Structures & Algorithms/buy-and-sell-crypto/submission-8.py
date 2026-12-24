class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = prices[0]
        profit = 0

        for r in range(len(prices)): #r represents window end
            profit = max(profit, prices[r] - minPrice)
            minPrice = min(minPrice, prices[r])

        return profit