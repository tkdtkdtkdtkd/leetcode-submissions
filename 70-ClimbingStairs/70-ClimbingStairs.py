# Last updated: 12/26/2026, 4:28:25 PM
class Solution:
    def climbStairs(self, n: int) -> int:
        if n==1 or n==2: return n
        dp1,dp2=2,1
        for i in range(3,n+1):
            dp0=dp1+dp2
            dp1,dp2=dp0,dp1
        return dp1