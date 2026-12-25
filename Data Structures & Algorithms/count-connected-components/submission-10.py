class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visit = set()
        for i in range(n):
            q = deque()
            if i not in visit:
                visit.add(i)
                q.append(i)
                while q:
                    node = q.popleft()
                    for nei in graph[node]:
                        if nei not in visit:
                            visit.add(nei)
                            q.append(nei)
                count += 1
        return count
