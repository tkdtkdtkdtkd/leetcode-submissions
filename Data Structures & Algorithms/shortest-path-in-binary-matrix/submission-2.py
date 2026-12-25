class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n=len(grid)
        if grid[0][0]!=0 or grid[n-1][n-1]!=0:
            return -1
        if n==1:
            return 1
        q=deque([(0,0,1)])
        dirs=[(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(-1,1),(1,-1)]
        while q:
            for i in range(len(q)):
                r,c,length=q.popleft()
                for dr,dc in dirs:
                    nr,nc=r+dr,c+dc
                    if nr==n-1 and nc==n-1:
                        return length+1
                    if 0<=nr<n and 0<=nc<n and grid[nr][nc]==0:
                        grid[nr][nc]=1
                        q.append((nr,nc,length+1))
        return -1