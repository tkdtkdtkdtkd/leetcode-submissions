class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp=[0]*(amount+1)
        dp[0]=1
        for coin in coins:
            for j in range(amount+1):
                if j-coin>=0:
                    dp[j]=dp[j]+dp[j-coin]
        return dp[amount]

        """
        dp=[[0]*(amount+1) for _ in range(n)]
        for i in range(n): dp[0]=1
        for i in range(n):
            for j in range(1,amount+1):
                dp[i][j]=dp[i-1][j] if i>0 else 0
                if j>coins[i]:
                    dp[i][j]+=dp[i][j-coins[i]]
        """