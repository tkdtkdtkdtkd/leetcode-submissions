class Solution:
    def maxAreaOfIsland(self, grid: List[List[str]]) -> int:
        m,n=len(grid),len(grid[0])
        dirs=[(0,1),(0,-1),(1,0),(-1,0)]
        q=deque()
        maxArea=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]==1:
                    area=1
                    grid[r][c]=0
                    q.append((r,c))
                    while q:
                        i,j=q.popleft()
                        for dr,dc in dirs:
                            nr,nc=i+dr,j+dc
                            if 0<=nr<m and 0<=nc<n and grid[nr][nc]==1:
                                area+=1
                                grid[nr][nc]=0
                                q.append((nr,nc))
                    maxArea=max(maxArea,area)
        return maxArea