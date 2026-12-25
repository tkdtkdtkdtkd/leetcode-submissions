class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        res=[]
        for crs,pre in prerequisites:
            graph[pre].append(crs)
        visit=set()
        cycle=set()
        def dfs(i):
            if i in cycle: return False
            if i in visit: return True
            cycle.add(i)
            for nei in graph[i]:
                if not dfs(nei): return False
            cycle.remove(i)
            visit.add(i)
            res.append(i)
            return True
        for i in range(numCourses):
            if not dfs(i): return []
        return res[::-1]