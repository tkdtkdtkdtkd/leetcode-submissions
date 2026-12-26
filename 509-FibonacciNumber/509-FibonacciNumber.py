# Last updated: 12/26/2026, 4:25:36 PM
class Solution:
    def fib(self, n: int) -> int:
        if n==0 or n==1: return n
        dp1,dp2=1,0
        for i in range(2,n+1):
            dp0=dp1+dp2
            dp1,dp2=dp0,dp1
        return dp0