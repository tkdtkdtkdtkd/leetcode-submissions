class Solution:
    def checkIfPrerequisite(
        self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]
    ) -> List[bool]:
        adj = [[] for _ in range(numCourses)]
        inDegree = [0] * numCourses
        pre_reqs = defaultdict(set)
        for u, v in prerequisites:
            adj[u].append(v)  # v depends on u
            inDegree[v] += 1
        q = deque()
        for i in range(numCourses):
            if inDegree[i] == 0:
                q.append(i)
        while q:
            course = q.popleft()
            for nei in adj[course]:
                pre_reqs[nei].add(course)
                pre_reqs[nei].update(pre_reqs[course])
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)
        return [u in pre_reqs[v] for u, v in queries]
