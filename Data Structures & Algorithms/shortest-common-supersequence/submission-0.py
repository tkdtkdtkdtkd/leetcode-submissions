class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        l1,l2=len(str1),len(str2)
        dp=[[""]*(l2+1) for _ in range(l1+1)]
        for i in range(1,l1+1):
            for j in range(1,l2+1):
                if str1[i-1]==str2[j-1]: dp[i][j]=dp[i-1][j-1]+str1[i-1]
                else:
                    n1,n2=len(dp[i-1][j]),len(dp[i][j-1])
                    if n1>=n2:
                        dp[i][j]=dp[i-1][j]
                    else:
                        dp[i][j]=dp[i][j-1]
        lcs=dp[l1][l2]
        l3=len(lcs)
        i,j,k=0,0,0
        res=""
        while k<l3:
            while i<l1 and str1[i]!=lcs[k]:
                res+=str1[i]
                i+=1
            while j<l2 and str2[j]!=lcs[k]:
                res+=str2[j]
                j+=1
            while i<l1 and j<l2 and str1[i]==str2[j]==lcs[k]:
                res+=str1[i]
                i+=1
                j+=1
                k+=1
        while i<l1:
            res+=str1[i]
            i+=1
        while j<l2:
            res+=str2[j]
            j+=1
        return res

