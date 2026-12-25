class Solution:
    def checkIfPrerequisite(
        self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]
    ) -> List[bool]:
        adj = [[] for _ in range(numCourses)]
        for u, v in prerequisites:
            adj[v].append(u)  # v depends on u

        memo = [None] * numCourses

        def dfs(i):
            if memo[i] is not None:
                return memo[i]

            res = set()
            for nei in adj[i]:
                res.add(nei)
                res.update(dfs(nei))

            memo[i] = res
            return res

        for i in range(numCourses):
            dfs(i)

        return [u in memo[v] for u, v in queries]
