class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        cache=[-1]*n
        def helper(i):
            if i==n:
                return 1
            if s[i]=='0': return 0
            if cache[i]!=-1: return cache[i]
            res=0
            if 1<=int(str(s[i]))<=26:
                res+=helper(i+1)
            if i+1<n and 1<=int(str(s[i]+s[i+1]))<=26:
                res+=helper(i+2)
            cache[i]=res
            return res
        #return helper(0)

        dp=[0]*(n+1)
        dp[n]=1
        for i in range(n-1,-1,-1):
            if s[i]=='0': continue
            if 1<=int(str(s[i]))<=26: dp[i]+=dp[i+1]
            if i+1<n and 1<=int(str(s[i]+s[i+1]))<=26:
                dp[i]+=dp[i+2]
        return dp[0]
            
        dp=[0]*(n+1)
        dp[0]=1
        for i in range(1,n+1):
            if s[i-1]=='0': continue
            if i>0 and 1<=int(str(s[i-1]))<=26: dp[i]=dp[i-1]
            if i>1 and s[i-2]!='0' and 1<=int(str(s[i-1]+s[i-2]))<=26:
                dp[i]+=dp[i-2]
        return dp[n]