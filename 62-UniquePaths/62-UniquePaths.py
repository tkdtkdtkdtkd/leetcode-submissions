# Last updated: 12/26/2026, 4:28:33 PM
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # @lru_cache(None)
        # def dp(r,c):
        #     if r==0 or c==0: return 1
        #     return dp(r-1,c)+dp(r,c-1)
        # return dp(m-1,n-1)

        dp=[1]*n
        for r in range(1,m):
            for c in range(1,n):
                dp[c]=dp[c]+dp[c-1]
        return dp[n-1]
    