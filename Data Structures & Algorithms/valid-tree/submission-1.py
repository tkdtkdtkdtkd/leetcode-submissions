class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        visited=set()
        graph=[[] for _ in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        def dfs(i,parent):
            visited.add(i)
            for nei in graph[i]:
                if nei==parent:
                    continue
                if nei in visited:
                    return False
                dfs(nei,i)
            return True
        for i in range(n):
            if i not in visited:
                if not dfs(i,i):
                    return False
        return len(visited)==n