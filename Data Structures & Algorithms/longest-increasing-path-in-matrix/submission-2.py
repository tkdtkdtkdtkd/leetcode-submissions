class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        visit=set()
        m,n=len(matrix),len(matrix[0])
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        cache=[[-1]*n for _ in range(m)]
        def dfs(i,j):
            if (i,j) in visit or i<0 or i==m or j<0 or j==n: return 0
            if cache[i][j]!=-1: return cache[i][j]
            visit.add((i,j))
            res=1
            for dr,dc in dirs:
                nr,nc=i+dr,j+dc
                if 0<=nr<m and 0<=nc<n and matrix[nr][nc]>matrix[i][j]:
                    res=max(res,1+dfs(nr,nc))
            visit.remove((i,j))
            cache[i][j]=res
            return res
        ans=1
        for r in range(m):
            for c in range(n):
                ans=max(ans,dfs(r,c))
        return ans
