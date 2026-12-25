class Solution:
    def minCostClimbingStairs(self,cost: list[int]) -> int:
        n=len(cost)
        if n==2: return min(cost[0],cost[1])
        dp=[0]*n
        for i in range(2,n):
            dp[i]=min(cost[i-1]+dp[i-1],cost[i-2]+dp[i-2])
        return min(cost[-1]+dp[-1],cost[-2]+dp[-2])