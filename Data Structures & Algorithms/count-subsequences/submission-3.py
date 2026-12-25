class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        ls,lt=len(s),len(t)
        cache=[[-1]*lt for _ in range(ls)]
        def dfs(i,j):
            if j==lt:
                return 1
            if i==ls:
                return 0
            if cache[i][j]!=-1: return cache[i][j]
            skip=dfs(i+1,j)
            include=0
            if s[i]==t[j]:
                include=dfs(i+1,j+1)
            cache[i][j]=skip+include
            return skip+include
        return dfs(0,0)