class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        dp1=dp2=1
        for i in range(n-1,-1,-1):
            if s[i]=='0':
                dp0=0
            else:
                dp0=dp1
                if i+1<n and '10'<=s[i]+s[i+1]<='26':
                    dp0+=dp2
            dp1,dp2=dp0,dp1
        return dp1
