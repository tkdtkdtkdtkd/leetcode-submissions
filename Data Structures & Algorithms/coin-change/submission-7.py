class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i][j] where i is the index and j is the target and dp[i][j] is the min number of coins to reach target amount
        # dp[i][j]=min(dp[i-1][j],dp[i][j-nums[i]])
        # i range of len of coins, j 0 to amount
        """
        base case-> dp[i][0]=0
        """
        n=len(coins)
        dp=[[float("inf")]*(amount+1) for i in range(n)]
        for i in range(n): dp[i][0]=0
        for i in range(n):
            for j in range(1,amount+1):
                dp[i][j]=dp[i-1][j] if i>0 else float("inf")
                if j-coins[i]>=0:
                    dp[i][j]=min(dp[i][j],1+dp[i][j-coins[i]])
        return dp[n-1][amount] if dp[n-1][amount]!=float("inf") else -1