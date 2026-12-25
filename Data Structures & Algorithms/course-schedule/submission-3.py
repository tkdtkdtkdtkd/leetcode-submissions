class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq_map = defaultdict(list)
        for course, pre in prerequisites:
            prereq_map[course].append(pre)
        vis = set()

        def dfs(course):
            if course in vis:
                return False
            if prereq_map[course] == []:
                return True
            vis.add(course)
            for prereq in prereq_map[course]:
                if not dfs(prereq):
                    return False
            vis.remove(course)
            prereq_map[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
