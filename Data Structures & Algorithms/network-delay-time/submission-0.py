class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph=defaultdict(list)
        for u,v,t in times:
            graph[u].append((v,t))
        shortest={}
        min_heap=[(0,k)]
        min_time=-float("inf")
        while min_heap:
            t1,n1=heapq.heappop(min_heap)
            if n1 in shortest: continue
            shortest[n1]=t1
            min_time=max(t1,min_time)
            for n2,t2 in graph[n1]:
                if n2 in shortest: continue
                heapq.heappush(min_heap,(t1+t2,n2))
        return int(min_time) if len(shortest)==n else -1
        