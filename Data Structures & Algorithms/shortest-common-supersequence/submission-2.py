class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        l1,l2=len(str1),len(str2)
        dp=[[0]*(l2+1) for _ in range(l1+1)]
        for i in range(1,l1+1):
            for j in range(1,l2+1):
                if str1[i-1]==str2[j-1]: dp[i][j]=dp[i-1][j-1]+1
                else:
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1])
        i,j=l1,l2
        lcs=[]
        while i>0 and j>0:
            if str1[i-1]==str2[j-1]:
                lcs.append(str1[i-1])
                i-=1
                j-=1
            elif dp[i-1][j]>=dp[i][j-1]:
                i-=1
            else: j-=1
        lcs="".join(reversed(lcs))
        i,j=0,0,
        res=[]
        for c in lcs:
            while i<l1 and str1[i]!=c:
                res.append(str1[i])
                i+=1
            while j<l2 and str2[j]!=c:
                res.append(str2[j])
                j+=1
            res.append(c)
            i+=1
            j+=1
        res.append(str1[i:])
        res.append(str2[j:])
        return "".join(res)
    