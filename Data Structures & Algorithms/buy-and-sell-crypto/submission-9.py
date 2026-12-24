class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        minimum = prices[0]

        for price in prices:
            minimum = min(minimum, price)
            best = max(best, price - minimum)
        return best