# Last updated: 12/25/2026, 4:08:59 PM
class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        out_degree = [0] * n
        adj = [set() for _ in range(n)]
        for a, b in trust:
            a -= 1
            b -= 1
            adj[b].add(a)
            out_degree[a] += 1
        for i in range(n):
            if out_degree[i] == 0 and i not in adj[i] and len(adj[i]) == n - 1:
                return i + 1
        return -1
