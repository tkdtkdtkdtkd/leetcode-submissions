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
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        edges=[]
        n=len(points)
        dsu=DSU(n)
        for i in range(n):
            xi,yi=points[i]
            for j in range(i+1,n):
                xj,yj=points[j]
                dist=abs(xi-xj)+abs(yi-yj)
                edges.append((dist,i,j))
        edges.sort()
        res=0
        for dist,u,v in edges:
            if dsu.union(u,v):
                res+=dist
        return res