class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        in_degree=[0]*numCourses
        adj=defaultdict(list)
        pre_reqs=defaultdict(set)
        for pre_req,course in prerequisites:
            adj[pre_req].append(course)
            in_degree[course]+=1
        q=deque([i for i in range(numCourses) if in_degree[i]==0])
        course_to_idx={}
        idx=0
        while q:
            course=q.popleft()
            course_to_idx[course]=idx
            idx+=1
            for nei_course in adj[course]:
                in_degree[nei_course]-=1
                if in_degree[nei_course]==0: q.append(nei_course)
                pre_reqs[nei_course].add(course)
                pre_reqs[nei_course].update(pre_reqs[course])
        res=[]
        for u,v in queries:
            res.append(u in pre_reqs[v])
        return res
