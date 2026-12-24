class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start, end = 0, 1
        best = 0

        while end < len(prices):
            if prices[end] < prices[start]: #reset window
                start = end
                end = start + 1
            else: # expand window
                best = max(best, prices[end] - prices[start])
                end += 1
        return best

                
