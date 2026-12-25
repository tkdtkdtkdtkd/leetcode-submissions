class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        cache={}
        def helper(i):
            if i==n:
                return 1
            if s[i]=='0':
                return 0
            if i in cache: return cache[i]
            single_digit=helper(i+1)
            double_digit=0
            if i+1<n and '10'<=s[i]+s[i+1]<='26':
                double_digit=helper(i+2)
            cache[i]=single_digit+double_digit
            return cache[i]
        # return helper(0)

        dp=[0]*(n+1)
        dp[n]=1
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
