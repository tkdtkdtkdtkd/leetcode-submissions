class Solution:
    def longestPalindrome(self, s: str) -> str:
        t=['!']
        for c in s:
            t.extend(['@',c])
        t.extend(['@','#'])
        n=len(t)
        p=[0]*n
        centre=r=max_len=max_centre=0
        for i in range(1,n-1):
            if i<r:
                mirror=centre*2-i
                p[i]=min(r-i,p[mirror])
            else: p[i]=0
            while t[i+p[i]+1]==t[i-p[i]-1]: p[i]+=1
            if i+p[i]>r:
                r=i+p[i]
                centre=i
            if p[i]>max_len:
                max_len=p[i]
                max_centre=i
        start=(max_centre-max_len-1)//2
        return s[start:start+max_len]
