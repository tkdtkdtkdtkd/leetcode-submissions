# Last updated: 12/26/2026, 4:25:51 PM
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n=len(cost)
        memo={}
        def dp(i):
            if i==0 or i==1: return 0
            if i in memo: return memo[i]
            memo[i]=min(dp(i-1)+cost[i-1],dp(i-2)+cost[i-2])
            return memo[i]
        return dp(n)

        dp1=dp2=0
        for i in range(2,n+1):
            dp0=min(dp2+cost[i-2],dp1+cost[i-1])
            dp1,dp2=dp0,dp1
        return dp0

        dp=[0]*(n+1)
        for i in range(2,n+1):
            dp[i]=min(dp[i-2]+cost[i-2],dp[i-1]+cost[i-1])
        return dp[n]
