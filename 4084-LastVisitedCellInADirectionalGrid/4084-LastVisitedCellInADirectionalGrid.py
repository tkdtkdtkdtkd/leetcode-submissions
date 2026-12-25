# Last updated: 12/25/2026, 4:04:13 PM
class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        vis=set()
        m,n=len(grid),len(grid[0])
        def dfs(r,c):
            vis.add((r,c))
            if grid[r][c]=='L':
                nr,nc=r,c-1
            elif grid[r][c]=='R':
                nr,nc=r,c+1
            elif grid[r][c]=='U':
                nr,nc=r-1,c
            else:
                nr,nc=r+1,c
            if nr<0 or nr==m or nc<0 or nc==n or (nr,nc) in vis:
                return [r,c]
            else: return dfs(nr,nc)
        return dfs(0,0)