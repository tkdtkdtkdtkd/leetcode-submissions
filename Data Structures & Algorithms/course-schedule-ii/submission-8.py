class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        res=[]
        in_degree=[0]*numCourses
        for crs,pre in prerequisites:
            graph[pre].append(crs)
            in_degree[crs]+=1
        q=deque()
        for i in range(numCourses):
            if in_degree[i]==0:
                q.append(i)
        while q:
            crs=q.popleft()
            res.append(crs)
            for nei in graph[crs]:
                in_degree[nei]-=1
                if in_degree[nei]==0:
                    q.append(nei)
        return res if len(res)==numCourses else []