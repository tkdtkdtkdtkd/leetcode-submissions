class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n=len(s)
        cache=[[-1]*n for _ in range(n)]

        def helper(i,j):
            if i>j: return 0
            if i==j: return 1
            if cache[i][j]!=-1: return cache[i][j]
            if s[i]==s[j]:
                cache[i][j]=helper(i+1,j-1)+2
            else: cache[i][j]=max(helper(i+1,j),helper(i,j-1))
            return cache[i][j]
        #return helper(0,n-1)

        dp=[[0]*n for _ in range(n)]

        for i in range(n-1,-1,-1):
            for j in range(n):
                if i>j: dp[i][j]=0
                elif i==j: dp[i][j]=1
                elif s[i]==s[j]: dp[i][j]=2+dp[i+1][j-1]
                else: dp[i][j]=max(dp[i+1][j],dp[i][j-1])
        return dp[0][n-1]