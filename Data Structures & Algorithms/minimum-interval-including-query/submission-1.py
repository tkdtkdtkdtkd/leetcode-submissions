class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        mp={}
        temp=queries.copy()
        queries.sort()
        intervals.sort()
        n=len(intervals)
        i=0
        min_heap=[]
        for q in queries:
            while i<n and intervals[i][0]<=q:
                l,r=intervals[i]
                heapq.heappush(min_heap,(r-l+1,r))
                i+=1
            while min_heap and min_heap[0][1]<q:
                heapq.heappop(min_heap)
            mp[q]=min_heap[0][0] if min_heap else -1
        return [mp[q] for q in temp]