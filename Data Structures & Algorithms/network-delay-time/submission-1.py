class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph=defaultdict(list)
        for u,v,t in times:
            graph[u].append((v,t))
        min_heap=[(0,k)]
        shortest={}
        while min_heap:
            time,node=heapq.heappop(min_heap)
            if node in shortest:
                continue
            shortest[node]=time
            for nei,t in graph[node]:
                if nei in shortest:
                    continue
                heapq.heappush(min_heap,(t+time,nei))
        return max(shortest.values()) if len(shortest)==n else -1