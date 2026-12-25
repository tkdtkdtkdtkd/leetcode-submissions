class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph=defaultdict(list)
        dist={}
        for s,d,p in flights:
            graph[s].append((d,p))
        min_heap=[(0,src,-1)]
        while min_heap:
            price,airport,stops=heapq.heappop(min_heap)
            if airport==dst: return price
            if stops>=k: continue
            if airport in dist and dist[airport]<=stops: continue
            dist[airport]=stops
            for new_airport,new_price in graph[airport]:
                new_cost=price+new_price
                new_stops=stops+1
                if new_stops<=k:
                    heapq.heappush(min_heap,(new_cost,new_airport,new_stops))
        return -1