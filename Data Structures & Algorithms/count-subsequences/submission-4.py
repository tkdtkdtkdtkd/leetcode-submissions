class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        ls,lt=len(s),len(t)
        cache=[[-1]*lt for _ in range(ls)]
        def dfs(i,j):
            if j==lt:
                return 1
            if i==ls:
                return 0
            if cache[i][j]!=-1: return cache[i][j]
            skip=dfs(i+1,j)
            include=0
            if s[i]==t[j]:
                include=dfs(i+1,j+1)
            cache[i][j]=skip+include
            return skip+include
        #return dfs(0,0)

        """
        dp[i][j] represents how many subsequences of t[:j+1] in s[:i+1]
        dp[i][j]=dp[i-1][j] how many subsequences of t[:j+1] in s[:i]
        if s[i]==t[j]:
            dp[i][j]+=dp[i-1][j-1] how many subsequences of t[:j] in s[:i]
        """

        dp=[[0]*(lt+1) for _ in range(ls+1)]
        for i in range(ls+1): dp[i][0]=1
        for i in range(1,ls+1):
            for j in range(1,lt+1):
                dp[i][j]=dp[i-1][j]
                if s[i-1]==t[j-1]:
                    dp[i][j]+=dp[i-1][j-1]
        return dp[ls][lt]