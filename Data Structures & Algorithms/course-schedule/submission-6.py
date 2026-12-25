class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqs=defaultdict(list)
        for crs,pre in prerequisites:
            prereqs[crs].append(pre)
        vis=set()
        def dfs(crs):
            if crs in vis:
                return False
            if not prereqs[crs]:
                return True
            vis.add(crs)
            for pre in prereqs[crs]:
                if not dfs(pre):
                    return False
            vis.remove(crs)
            prereqs[crs]=[]
            return True
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True