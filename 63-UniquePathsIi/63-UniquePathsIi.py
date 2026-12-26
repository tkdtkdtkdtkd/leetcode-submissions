# Last updated: 12/26/2026, 4:28:31 PM
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m,n=len(obstacleGrid),len(obstacleGrid[0])
        if obstacleGrid[0][0]==1: return 0
        dp=[0]*n
        c=0
        while c<n and obstacleGrid[0][c]==0:
            dp[c]=1
            c+=1
        for r in range(1,m):
            if obstacleGrid[r][0]==1: dp[0]=0
            for c in range(1,n):
                if obstacleGrid[r][c]==1:
                    dp[c]=0
                else:
                    dp[c]+=dp[c-1]
        return dp[n-1]