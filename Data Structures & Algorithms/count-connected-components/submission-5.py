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
                res+=1
                q=deque()
                q.append(i)
                visited.add(i)
                while q:
                    cur=q.popleft()
                    for nei in graph[cur]:
                        if nei not in visited:
                            q.append(nei)
                            visited.add(nei)
        return res