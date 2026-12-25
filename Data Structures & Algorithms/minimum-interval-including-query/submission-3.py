class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        events=[]
        for s,e in intervals:
            events.append((s,0,e-s+1,e))
            events.append((e,2,None,None))
        for i,q in enumerate(queries):
            events.append((q,1,None,i))
        events.sort()
        min_heap=[]
        res=[-1]*len(queries)
        for coord,coord_type,length,idx in events:
            if coord_type==0:
                heapq.heappush(min_heap,(length,idx))
            elif coord_type==2: pass
            else:
                while min_heap and min_heap[0][1]<coord:
                    heapq.heappop(min_heap)
                if min_heap:
                    res[idx]=min_heap[0][0]
        return res