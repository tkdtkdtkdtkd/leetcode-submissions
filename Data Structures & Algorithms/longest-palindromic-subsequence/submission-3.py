class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        cache = [[-1] * n for _ in range(n)]

        def helper(i,j):
            if i>j: return 0
            if i==j: return 1
            if cache[i][j]!=-1: return cache[i][j]
            if s[i]==s[j]:
                cache[i][j]=helper(i+1,j-1)+2
            else: cache[i][j]=max(helper(i+1,j),helper(i,j-1))
            return cache[i][j]
        return helper(0,n-1)