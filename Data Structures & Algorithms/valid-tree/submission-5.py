class DSU:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.size = [0] * n

    def find(self, x):
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x

    def union(self, x1, x2):
        p1, p2 = self.find(x1), self.find(x2)
        if p1 == p2:
            return False
        if self.size[p1] >= self.size[p2]:
            self.par[p2] = p1
            self.size[p1] += self.size[p2]
        else:
            self.par[p1] = p2
            self.size[p2] += self.size[p1]
        return True

    def is_connected(self, x1, x2):
        return self.find(x1) == self.find(x2)


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visit = set()
        visit.add(0)
        q=deque([(0,-1)])
        while q:
            node,parent=q.popleft()
            for nei in adj[node]:
                if nei==parent: continue
                if nei in visit: return False
                visit.add(nei)
                q.append((nei,node))
        return len(visit)==n

        