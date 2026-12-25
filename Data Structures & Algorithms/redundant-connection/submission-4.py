class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n=len(edges)
        par=[i for i in range(n+1)]
        rank=[1]*(n+1)
        def find(x):
            while x!=par[x]:
                par[x]=par[par[x]]
                x=par[x]
            return x
        def union(x1,x2):
            n1,n2=find(x1),find(x2)
            if n1==n2:
                return False
            if rank[n1]>=rank[n2]:
                par[n2]=n1
                rank[n1]+=rank[n2]
            else:
                par[n1]=n2
                rank[n2]+=rank[n1]
            return True
        for u,v in edges:
            if not union(u,v):
                return [u,v]