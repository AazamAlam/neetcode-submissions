class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        r = 0 #window end
        minPrice = prices[0]
        profit = 0

        for r in range(len(prices)):
            profit = max(profit, prices[r] - minPrice)
            minPrice = min(minPrice, prices[r])

        return profit