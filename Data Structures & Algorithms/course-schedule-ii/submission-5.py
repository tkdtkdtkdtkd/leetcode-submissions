class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        visited, in_cycle = set(), set()
        for crs, pre in prerequisites:
            graph[crs].append(pre)
        res = []

        def dfs(i):
            if i in in_cycle:
                return False
            if i in visited:
                return True
            in_cycle.add(i)
            for nei in graph[i]:
                if not dfs(nei):
                    return False
            visited.add(i)
            in_cycle.remove(i)
            res.append(i)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
        return res
