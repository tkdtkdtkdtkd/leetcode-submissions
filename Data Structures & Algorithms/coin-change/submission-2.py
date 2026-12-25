class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i][j] where i is the index and j is the target and dp[i][j] is the min number of coins to reach target amount
        # dp[i][j]=min(dp[i-1][j],dp[i][j-nums[i]])
        dp=[[float("inf")]*(amount+1) for _ in range(len(coins))]
        for i in range(len(coins)): dp[i][0]=0
        coins.sort(reverse=True)
        for i in range(len(coins)):
            for j in range(amount+1):
                if j-coins[i]>=0:
                    dp[i][j]=min(dp[i-1][j],1+dp[i][j-coins[i]])
        return -1 if dp[len(coins)-1][amount]==float("inf") else dp[len(coins)-1][amount]
        