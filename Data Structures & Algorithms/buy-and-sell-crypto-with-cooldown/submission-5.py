class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp1_buy=dp2_buy=dp1_sell=0
        for i in range(n - 1, -1, -1):
            dp0_buy = max(dp1_sell - prices[i], dp1_buy)
            dp0_sell = max(dp2_buy + prices[i], dp1_sell)
            dp2_buy=dp1_buy
            dp1_buy=dp0_buy
            dp1_sell=dp0_sell
        return dp1_buy
