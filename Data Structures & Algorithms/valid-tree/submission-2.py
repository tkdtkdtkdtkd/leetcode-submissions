class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        visited = set()
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(i, parent):
            visited.add(i)
            for nei in graph[i]:
                if nei == parent:
                    continue
                if nei in visited:
                    return False
                if not dfs(nei, i):
                    return False
            return True

        return dfs(0, -1) and len(visited) == n
