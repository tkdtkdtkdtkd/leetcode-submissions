class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        min_heap=[(0,0)]
        n=len(points)
        visit=set()
        res=0
        while min_heap:
            dist,i=heapq.heappop(min_heap)
            if i in visit: continue
            res+=dist
            visit.add(i)
            for j in range(n):
                if j in visit: continue
                d=abs(points[i][0]-points[j][0])+abs(points[i][1]-points[j][1])
                heapq.heappush(min_heap,(d,j))
        return res