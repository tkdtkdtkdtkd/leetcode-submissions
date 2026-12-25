# Last updated: 12/25/2026, 4:04:14 PM
class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n=len(colors)
        parent=[-1]*n
        bad=[0]*n
        order=[0]
        adj=[[] for _ in range(n)]
        nxt={'R':'B','B':'W','W':'R'}
        for u,v in edges:
            if colors[u]==colors[v]: return -1
            adj[u].append(v)
            adj[v].append(u)
        for u in order:
            for v in adj[u]:
                if v==parent[u]: continue
                parent[v]=u
                order.append(v)
        for v in order[1:]:
            u=parent[v]
            if colors[v]!=nxt[colors[u]]: bad[0]+=1
        for v in order[1:]:
            u=parent[v]
            if colors[v]==nxt[colors[u]]: bad[v]=bad[u]+1
            else: bad[v]=bad[u]-1
        for u in range(n):
            if bad[u]==0 and len(adj[u])<=2:
                return u
        return -1