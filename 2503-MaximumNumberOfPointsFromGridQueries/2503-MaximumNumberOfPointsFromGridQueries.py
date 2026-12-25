# Last updated: 12/25/2026, 4:05:39 PM
class Solution:
    def maxPoints(self, grid: list[list[int]], queries: list[int]) -> list[int]:
        m,n=len(grid),len(grid[0])
        visit=set()
        sorted_queries=sorted([(q,i) for i,q in enumerate(queries)])
        answer=[0]*len(queries)
        visit.add((0,0))
        cnt=0
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        min_heap=[(grid[0][0],0,0)]
        for q,i in sorted_queries:
            while min_heap and min_heap[0][0]<q:
                val,r,c=heapq.heappop(min_heap)
                cnt+=1
                for dr,dc in dirs:
                    nr,nc=r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n and (nr,nc) not in visit:
                        visit.add((nr,nc))
                        heapq.heappush(min_heap,(grid[nr][nc],nr,nc))
            answer[i]=cnt
        return answer