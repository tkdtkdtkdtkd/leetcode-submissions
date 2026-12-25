class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        query_with_idx=[(q,i) for i,q in enumerate(queries)]
        query_with_idx.sort()
        min_heap=[]
        intervals.sort()
        i=0
        res=[-1]*len(queries)
        for q,idx in query_with_idx:
            while i<len(intervals) and intervals[i][0]<=q:
                s,e=intervals[i][0],intervals[i][1]
                l=e-s+1
                heapq.heappush(min_heap,(l,e))
                i+=1
            while min_heap and min_heap[0][1]<q:
                heapq.heappop(min_heap)
            if min_heap: res[idx]=min_heap[0][0]
        return res
