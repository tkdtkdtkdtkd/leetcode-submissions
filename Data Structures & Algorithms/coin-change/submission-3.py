class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i][j] where i is the index and j is the target and dp[i][j] is the min number of coins to reach target amount
        # dp[i][j]=min(dp[i-1][j],dp[i][j-nums[i]])

        dp = [float("inf")] * (amount + 1)
        dp[0] = 0
        coins.sort(reverse=True)
        for i in range(len(coins)):
            new_dp = [float("inf")] * (amount + 1)
            for j in range(amount + 1):
                new_dp[j]=dp[j]
                if j - coins[i] >= 0:
                    new_dp[j] = min(dp[j], 1 + new_dp[j - coins[i]])
            dp = new_dp
        return -1 if dp[amount] == float("inf") else dp[amount]
