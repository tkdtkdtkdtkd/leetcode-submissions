# Last updated: 12/25/2026, 4:07:36 PM
class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        connections=set(tuple(c) for c in connections)
        adj=[[] for _ in range(n)]
        for u,v in connections:
            adj[u].append(v)
            adj[v].append(u)
        visit=set()
        visit.add(0)
        to_reverse=0
        def dfs(node):
            nonlocal to_reverse
            for nei in adj[node]:
                if nei not in visit:
                    if (nei,node) not in connections: to_reverse+=1
                    visit.add(nei)
                    dfs(nei)
        dfs(0)
        return to_reverse