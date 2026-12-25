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
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        indexed_edges=[(u,v,w,i) for i,[u,v,w] in enumerate(edges)]
        indexed_edges.sort(key=lambda x: x[2])
        def get_mst(include_idx=-1,exclude_idx=-1):
            dsu=DSU(n)
            weight=edges_used=0
            if include_idx!=-1:
                u,v,w,i=indexed_edges[include_idx]
                if dsu.union(u,v):
                    weight+=w
                    edges_used+=1
            for u,v,w,i in indexed_edges:
                if i==exclude_idx: continue
                if dsu.union(u,v):
                    weight+=w
                    edges_used+=1
            return weight if edges_used==n-1 else float("inf")

        base_weight=get_mst()
        critical,pseudo_critical=[],[]
        for idx,(u,v,w,i) in enumerate(indexed_edges):
            if get_mst(exclude_idx=i)>base_weight:
                critical.append(i)
            elif get_mst(include_idx=idx)==base_weight:
                pseudo_critical.append(i)
        return [critical,pseudo_critical]

        