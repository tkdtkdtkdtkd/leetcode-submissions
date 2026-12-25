class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        dp=[False]*(len(p)+1)
        dp[0]=True
        for j in range(2,len(p)+1):
            if p[j-1]=='*': dp[j]=dp[j-2]
        for i in range(1,len(s)+1):
            prev=dp[0]
            dp[0]=False
            for j in range(1,len(p)+1):
                temp=dp[j]
                temp2=dp[j-1]
                if p[j-1] in (s[i-1],'.'):
                    dp[j]=prev
                elif p[j-1]=='*':
                    dp[j]=dp[j-2]
                    if p[j-2] in (s[i-1],'.'):
                        dp[j]=dp[j] or temp
                else: dp[j]=False
                prev=temp
        return dp[len(p)]