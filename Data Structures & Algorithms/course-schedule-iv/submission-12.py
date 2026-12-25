class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj=[[] for _ in range(numCourses)]
        in_degree=[0]*numCourses
        pre_reqs=defaultdict(set)
        for u,v in prerequisites:
            adj[u].append(v)
            in_degree[v]+=1
        q=deque()
        for i in range(numCourses):
            if in_degree[i]==0: q.append(i)
        while q:
            course=q.popleft()
            for nei in adj[course]:
                pre_reqs[nei].add(course)
                pre_reqs[nei].update(pre_reqs[course])
                in_degree[nei]-=1
                if in_degree[nei]==0:
                    q.append(nei)
        return [u in pre_reqs[v] for u,v in queries]