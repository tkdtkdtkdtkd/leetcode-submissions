class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        dp = [[0] * 2 for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(2):
                nothing = dp[i + 1][j] if i + 1 < n else 0
                if j == 0:
                    buy = dp[i + 1][1] - prices[i] if i + 1 < n else -prices[i]
                    dp[i][j] = max(nothing, buy)
                else:
                    sell = dp[i + 2][0] + prices[i] if i + 2 < n else prices[i]
                    dp[i][j] = max(nothing, sell)
        return dp[0][0]
