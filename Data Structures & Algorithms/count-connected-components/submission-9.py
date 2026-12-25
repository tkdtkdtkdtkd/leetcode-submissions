class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count=0
        graph=[[] for _ in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visit=set()
        def dfs(i):
            for nei in graph[i]:
                if nei not in visit:
                    visit.add(nei)
                    dfs(nei)
        for i in range(n):
            if i not in visit:
                visit.add(i)
                dfs(i)
                count+=1
        return count