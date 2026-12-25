class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_start,res_len=0,1
        def helper(l,r):
            nonlocal res_start,res_len
            while l>=0 and r<len(s) and s[l]==s[r]:
                if (r-l+1)>res_len:
                    res_start=l
                    res_len=r-l+1
                l-=1
                r+=1  
        for i in range(len(s)):
            helper(i,i)
            helper(i,i+1)
        return s[res_start:res_start+res_len]