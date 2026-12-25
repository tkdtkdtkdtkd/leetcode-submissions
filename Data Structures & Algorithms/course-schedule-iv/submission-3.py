class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj=defaultdict(list)
        for pre,course in prerequisites:
            adj[course].append(pre)
        pre_reqs=defaultdict(set)
        def dfs(i):
            if i in pre_reqs: return pre_reqs[i]
            for nei in adj[i]:
                pre_reqs[i].add(nei)
                pre_reqs[i].update(dfs(nei))
            return pre_reqs[i]
        for i in range(numCourses):
            dfs(i)
        res=[]
        for u,v in queries: res.append(u in pre_reqs[v])
        return res