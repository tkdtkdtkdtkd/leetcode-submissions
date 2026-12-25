class Solution:
    def minCostClimbingStairs(self,cost: list[int]) -> int:
        n=len(cost)
        if n==2: return min(cost[0],cost[1])
        dp=[0]*n
        stair1=cost[0]
        stair2=cost[1]
        for c in cost[2:]:
            stair3=c+min(stair1,stair2)
            stair1=stair2
            stair2=stair3
        return min(stair1,stair2)