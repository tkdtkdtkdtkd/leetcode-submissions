class Solution:
    def longestPalindrome(self, s: str) -> str:
        t=""
        for c in s:
            t+='#'+c
        t+='#'
        n=len(t)
        p=[1]*n
        l,r=-1,0
        for i in range(n):
            p[i]=max(1,min(r-i,p[l+r-i]))
            while i+p[i]<n and i-p[i]>=0 and t[i+p[i]]==t[i-p[i]]:
                p[i]+=1
            if i+p[i]>r:
                l=i-p[i]
                r=i+p[i]
        res_len,res_start=1,0
        for i in range(n):
            if p[i]-1>res_len:
                res_len=p[i]-1
                res_start=(i-p[i]+1)//2
        return s[res_start:res_start+res_len]