class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n=len(s)
        cache=[[-1]*n for _ in range(n)]
        def helper(i,j):
            if i<0 or j==n: return 0
            if cache[i][j]!=-1: return cache[i][j]
            if s[i]==s[j]:
                cache[i][j]=(1 if i==j else 2)+helper(i-1,j+1)
            else: cache[i][j]=max(helper(i-1,j),helper(i,j+1))
            return cache[i][j]
        res=1
        for i in range(n):
            res=max(helper(i,i),helper(i,i+1),res)
        return res