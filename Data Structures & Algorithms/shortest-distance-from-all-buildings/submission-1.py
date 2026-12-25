class Solution:
    def shortestDistance(self, grid: List[List[int]]) -> int:
        number_of_buildings=0
        m,n=len(grid),len(grid[0])
        for r in range(m):
            for c in range(n): 
                if grid[r][c]==1: number_of_buildings+=1
        dirs=[(0,1),(1,0),(-1,0),(0,-1)]
        res=float("inf")
        for r in range(m):
            for c in range(n):
                if grid[r][c]==0:
                    visit=set()
                    q=deque()
                    visit.add((r,c))
                    q.append((r,c,0))
                    count=0
                    dist=0
                    while q:
                        i,j,d=q.popleft()
                        if grid[i][j]==1:
                            count+=1
                            dist+=d
                            if count==number_of_buildings:
                                res=min(res,dist)
                                break
                        elif grid[i][j]==0:
                            for dr,dc in dirs:
                                nr,nc=i+dr,j+dc
                                if 0<=nr<m and 0<=nc<n and (nr,nc) not in visit:
                                    visit.add((nr,nc))
                                    q.append((nr,nc,d+1))
        return res if res!=float("inf") else -1


                        
                        


