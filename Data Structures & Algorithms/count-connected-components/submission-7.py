class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph=[[] for _ in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visited=set()
        res=0
        for i in range(n):
            if i not in visited:
                q=deque()
                visited.add(i)
                q.append(i)
                while q:
                    cur=q.popleft()
                    for nei in graph[cur]:
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
                res+=1
        return res