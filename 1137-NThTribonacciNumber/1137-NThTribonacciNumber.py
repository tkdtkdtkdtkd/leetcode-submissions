# Last updated: 12/26/2026, 4:25:21 PM
class Solution:
    def tribonacci(self, n: int) -> int:
        if n==0 or n==1: return n
        dp1,dp2,dp3=1,1,0
        for i in range(3,n+1):
            dp0=dp1+dp2+dp3
            dp1,dp2,dp3=dp0,dp1,dp2
        return dp1