class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m,n=len(grid),len(grid[0])
        dirs=[(0,1),(0,-1),(1,0),(-1,0)]
        islands=0
        q=deque()
        for r in range(m):
            for c in range(n):
                if grid[r][c]=="1":
                    grid[r][c]="0"
                    q.append((r,c))
                    while q:
                        i,j=q.popleft()
                        for dr,dc in dirs:
                            nr,nc=i+dr,j+dc
                            if nr>=0 and nr<m and nc>=0 and nc<n and grid[nr][nc]=="1":
                                grid[nr][nc]="0"
                                q.append((nr,nc))
                    islands+=1
        return islands