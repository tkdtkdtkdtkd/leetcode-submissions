class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        shortest={}
        min_heap=[(0,k)]
        graph=defaultdict(list)
        for u,v,t in times:
            graph[u].append((v,t))
        res=0
        while min_heap:
            time,node=heapq.heappop(min_heap)
            if node in shortest: continue
            shortest[node]=time
            res=max(time,res)
            for nei,extra_time in graph[node]:
                if nei in shortest: continue
                new_time=time+extra_time
                heapq.heappush(min_heap,(new_time,nei))
        return res if len(shortest)==n else -1