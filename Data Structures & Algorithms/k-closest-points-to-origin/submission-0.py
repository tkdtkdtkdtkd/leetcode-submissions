from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        for [xi,yi] in points:
            dist=sqrt(xi*xi+yi*yi)
            heapq.heappush(heap,(-dist,[xi,yi]))
            if len(heap)>k:
                heapq.heappop(heap)
        res=[]
        for (_,[xi,yi]) in heap:
            res.append([xi,yi])
        return res