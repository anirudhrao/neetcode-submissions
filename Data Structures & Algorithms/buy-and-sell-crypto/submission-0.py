class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i, j = 0, 1
        max_profit = 0
        while j < len(prices):
            if prices[i] > prices[j]:
                i = j
            else:
                curr_profit = prices[j] - prices[i]
                max_profit = max(curr_profit,  max_profit)
            j += 1
        return max_profit