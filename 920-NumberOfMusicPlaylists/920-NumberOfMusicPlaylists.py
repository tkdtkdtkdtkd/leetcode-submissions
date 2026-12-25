# Last updated: 12/25/2026, 4:09:19 PM
from math import factorial

class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        mod=10**9+7
        if n==goal: return (factorial(n))%mod
        #i songs played so far, j distinct songs
        @lru_cache(None)
        def helper(i,j):
            if i==goal:
                return 1 if j==n else 0
            ways=((n-j)*helper(i+1,j+1))%mod
            if j>k:
                ways=(ways+(j-k)*helper(i+1,j))%mod
            return ways
        #return helper(0,0)

        dp=[[0]*(n+1) for _ in range(goal+1)]
        dp[goal][n]=1
        for i in range(goal-1,-1,-1):
            for j in range(min(n,i),-1,-1):
                if j<n:
                    dp[i][j]=((n-j)*dp[i+1][j+1])%mod
                if j>k:
                    dp[i][j]=(dp[i][j]+(j-k)*dp[i+1][j])%mod
        return dp[0][0]