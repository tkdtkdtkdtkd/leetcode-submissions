
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0])
        dirs=[(0,1),(0,-1),(1,0),(-1,0)]
        
        maxArea=0

        def dfs(r,c):
            area=1
            for dr,dc in dirs:
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n and grid[nr][nc]==1:
                    grid[nr][nc]=0
                    area+=dfs(nr,nc)
            return area

        for r in range(m):
            for c in range(n):
                if grid[r][c]==1:
                    grid[r][c]=0
                    maxArea=max(maxArea,dfs(r,c))
        return maxArea        