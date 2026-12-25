class DSU:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x

    def union(self, x1, x2):
        n1, n2 = self.find(x1), self.find(x2)
        if n1 == n2:
            return False
        if self.rank[n1] >= self.rank[n2]:
            self.par[n2] = n1
            self.rank[n1] += self.rank[n2]
        else:
            self.par[n1] = n2
            self.rank[n2] += self.rank[n1]
        return True

    def is_connected(self, x1, x2):
        return self.find(x1) == self.find(x2)

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        dsu=DSU(n)
        for u,v in edges:
            if not dsu.union(u,v):
                return False
        return True

        