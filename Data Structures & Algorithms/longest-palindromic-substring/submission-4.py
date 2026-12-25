class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_start,res_len,n=0,1,len(s)
        dp=[[False]*n for _ in range(n)]
        for i in range(n-1,-1,-1):
            for j in range(i,n):
                if s[i]==s[j] and (j-i<=2 or dp[i+1][j-1]):
                    dp[i][j]=True
                    if j-i+1>res_len:
                        res_len=j-i+1
                        res_start=i
        return s[res_start:res_start+res_len]
