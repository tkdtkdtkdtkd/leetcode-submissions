class DSU:
    def __init__(self,n):
        self.par=[i for i in range(n)]
        self.size=[0]*n
    def find(self,x):
        while x!=self.par[x]:
            self.par[x]=self.par[self.par[x]]
            x=self.par[x]
        return x
    def union(self,x1,x2):
        p1,p2=self.find(x1),self.find(x2)
        if p1==p2:
            return False
        if self.size[p1]>=self.size[p2]:
            self.par[p2]=p1
            self.size[p1]+=self.size[p2]
        else:
            self.par[p1]=p2
            self.size[p2]+=self.size[p1]
        return True
    def is_connected(self,x1,x2):
        return self.find(x1)==self.find(x2)

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n=len(grid)
        dsu=DSU(n*n)
        positions=sorted((grid[r][c],r,c) for r in range(n) for c in range(n))
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        for t,r,c in positions:
            for dr,dc in dirs:
                nr,nc=r+dr,c+dc
                if 0<=nr<n and 0<=nc<n and grid[nr][nc]<=t:
                    dsu.union(r*n+c,nr*n+nc)
                if dsu.is_connected(0,(n-1)*n+n-1): return t

