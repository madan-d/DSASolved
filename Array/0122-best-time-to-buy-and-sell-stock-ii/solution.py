class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        stock = prices[0]
        l = len(prices)
        for i in range(l):
            if stock<prices[i]:
                maxProfit += prices[i] - stock
            stock = prices[i]
        return maxProfit
