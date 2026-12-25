class Solution:
    def shortestDistance(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0])
        total_dist=[[0]*n for _ in range(m)]
        buildings_reached=[[0]*n for _ in range(m)]
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        total_buildings=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]==1:
                    total_buildings+=1
                    visit=set([(r,c)])
                    q=deque([(r,c,0)])
                    while q:
                        i,j,d=q.popleft()
                        for dr,dc in dirs:
                            nr,nc=i+dr,j+dc
                            if 0<=nr<m and 0<=nc<n and (nr,nc) not in visit and grid[nr][nc]==0:
                                total_dist[nr][nc]+=d+1
                                buildings_reached[nr][nc]+=1
                                visit.add((nr,nc))
                                q.append((nr,nc,d+1))
        res=float("inf")
        for r in range(m):
            for c in range(n):
                if grid[r][c]==0 and buildings_reached[r][c]==total_buildings:
                    res=min(res,total_dist[r][c])
        return res if res!=float("inf") else -1


