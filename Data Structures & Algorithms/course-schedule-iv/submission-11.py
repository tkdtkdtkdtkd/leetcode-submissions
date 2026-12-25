class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj=[[] for _ in range(numCourses)]
        for u,v in prerequisites:
            adj[v].append(u)
        memo=defaultdict(set)
        def dfs(i):
            if i in memo: return memo[i]
            for nei in adj[i]:
                memo[i].add(nei)
                memo[i].update(dfs(nei))
            return memo[i]
        for i in range(numCourses): dfs(i)
        return [u in memo[v] for u,v in queries]