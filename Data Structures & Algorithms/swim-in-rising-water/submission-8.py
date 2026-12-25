class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n=len(grid)
        max_h=min_h=grid[0][0]
        visit=set()
        for r in range(n):
            max_h=max(max_h,max(grid[r]))
            min_h=min(min_h,min(grid[r]))
        def dfs(r,c,t):
            if not (0<=r<n and 0<=c<n and grid[r][c]<=t and (r,c) not in visit):
                return False
            if r==n-1 and c==n-1: return True
            visit.add((r,c))
            return dfs(r+1,c,t) or dfs(r,c+1,t) or dfs(r-1,c,t) or dfs(r,c-1,t)
        l,r=min_h,max_h
        while l<r:
            m=(l+r)//2
            if dfs(0,0,m):
                r=m
            else: l=m+1
            visit.clear()
        return r

