# Last updated: 12/26/2026, 4:28:29 PM
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        dp=[0]*n
        for r in range(m):
            for c in range(n):
                val=grid[r][c]
                if r==0 and c==0: dp[c]=val
                elif r==0: dp[c]=val+dp[c-1]
                elif c==0: dp[c]=val+dp[c]
                else: dp[c]=val+min(dp[c-1],dp[c])
        return dp[-1]