# Last updated: 12/25/2026, 4:08:33 PM
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n=len(grid)
        if grid[0][0]==1 or grid[n-1][n-1]==1: return -1
        q=deque()
        visit=set()
        visit.add((0,0))
        q.append((0,0,1))
        dirs=[(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)]
        while q:
            r,c,l=q.popleft()
            if r==n-1 and c==n-1: return l
            for dr,dc in dirs:
                nr,nc=r+dr,c+dc
                if 0<=nr<n and 0<=nc<n and grid[nr][nc]==0 and (nr,nc) not in visit:
                    visit.add((nr,nc))
                    q.append((nr,nc,l+1))
        return -1