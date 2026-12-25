class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        def helper(i,j):
            if j<0: return i<0
            if i>=0 and (p[j]=='.' or s[i]==p[j]):
                return helper(i-1,j-1)
            if p[j]=='*':
                res=helper(i,j-2)
                if i>=0 and (p[j-1] in (s[i],'.')):
                    res=res or helper(i-1,j)
                return res
            return False
        # return helper(len(s)-1,len(p)-1)

        dp=[[False]*(len(p)+1) for _ in range(len(s)+1)]
        dp[0][0]=True
        for j in range(2,len(p)+1):
            if p[j-1]=='*': dp[0][j]=dp[0][j-2]
        for i in range(1,len(s)+1):
            for j in range(1,len(p)+1):
                if p[j-1] in (s[i-1],'.'):
                    dp[i][j]=dp[i-1][j-1]
                elif p[j-1]=='*':
                    dp[i][j]=dp[i][j-2]
                    if p[j-2] in (s[i-1],'.'):
                        dp[i][j]=dp[i][j] or dp[i-1][j]
                else: dp[i][j]=False
        return dp[len(s)][len(p)]