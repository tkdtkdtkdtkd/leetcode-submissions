# Last updated: 12/25/2026, 4:11:19 PM
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        m,n=len(heights),len(heights[0])
        pacific=[[False]*n for _ in range(m)]
        atlantic=[[False]*n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if r==0 or c==0: pacific[r][c]=True
                if r==m-1 or c==n-1: atlantic[r][c]=True
        visit=set()
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        def dfs1(r,c):
            for dr,dc in dirs:
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n and (nr,nc) not in visit and heights[nr][nc]>=heights[r][c]:
                    visit.add((nr,nc))
                    pacific[nr][nc]=pacific[r][c]
                    dfs1(nr,nc)
        def dfs2(r,c):
            for dr,dc in dirs:
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n and (nr,nc) not in visit and heights[nr][nc]>=heights[r][c]:
                    visit.add((nr,nc))
                    atlantic[nr][nc]=atlantic[r][c]
                    dfs2(nr,nc)
        for r in range(m):
            for c in range(n):
                if r==0 or c==0:
                    visit.add((r,c))
                    dfs1(r,c)
        visit.clear()
        for r in range(m):
            for c in range(n):
                if r==m-1 or c==n-1:
                    visit.add((r,c))
                    dfs2(r,c)
        res=[]
        for r in range(m):
            for c in range(n):
                if pacific[r][c] and atlantic[r][c]: res.append([r,c])
        return res
            