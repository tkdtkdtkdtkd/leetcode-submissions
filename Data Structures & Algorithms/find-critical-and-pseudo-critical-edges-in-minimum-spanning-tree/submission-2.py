class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.n = n

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.rank[root_i] < self.rank[root_j]:
                root_i, root_j = root_j, root_i
            self.parent[root_j] = root_i
            if self.rank[root_i] == self.rank[root_j]:
                self.rank[root_i] += 1
            self.n -= 1
            return True
        return False

class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        # Keep track of original indices while preserving edge data
        indexed_edges = [edge + [i] for i, edge in enumerate(edges)]
        
        # Sort edges by weight
        indexed_edges.sort(key=lambda x: x[2])
        
        def get_mst(exclude_sorted_idx=-1, include_sorted_idx=-1):
            uf = UnionFind(n)
            weight = 0
            
            # Force include an edge if specified (using its sorted index)
            if include_sorted_idx != -1:
                u, v, w, idx = indexed_edges[include_sorted_idx]
                if uf.union(u, v):
                    weight += w
            
            for j, (u, v, w, idx) in enumerate(indexed_edges):
                if j == exclude_sorted_idx:
                    continue
                if uf.union(u, v):
                    weight += w
            
            return weight if uf.n == 1 else float('inf')

        mst_weight = get_mst()
        critical = []
        pseudo_critical = []
        
        for i in range(len(indexed_edges)):
            original_idx = indexed_edges[i][3]
            
            # Check if critical (excluding it increases MST weight or disconnects graph)
            if get_mst(exclude_sorted_idx=i) > mst_weight:
                critical.append(original_idx)
            # Check if pseudo-critical (forcing it still results in a valid MST of minimum weight)
            elif get_mst(include_sorted_idx=i) == mst_weight:
                pseudo_critical.append(original_idx)
                
        return [critical, pseudo_critical]