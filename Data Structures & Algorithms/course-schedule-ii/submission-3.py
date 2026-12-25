class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph=[[] for _ in range(numCourses)]
        visited=[0]*numCourses
        for u,v in prerequisites:
            graph[v].append(u)
        res=[]
        def dfs(i):
            if visited[i]==1:
                return False
            if visited[i]==2:
                return True
            visited[i]=1
            for nei in graph[i]:
                if not dfs(nei):
                    return False
            visited[i]=2
            res.append(i)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return []
        return res[::-1]