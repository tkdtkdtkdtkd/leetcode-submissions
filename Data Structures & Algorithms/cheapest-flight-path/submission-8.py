class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph=defaultdict(list)
        dist={}
        for u,v,p in flights:
            graph[u].append((v,p))
        min_heap=[(0,src,-1)]
        while min_heap:
            price,airport,stops=heapq.heappop(min_heap)
            if airport==dst: return price
            if stops>=k: continue
            if airport in dist and dist[airport]<=stops: continue
            dist[airport]=stops
            for new_airport,extra_price in graph[airport]:
                new_price=price+extra_price
                new_stops=stops+1
                if new_stops<=k:
                    heapq.heappush(min_heap,(new_price,new_airport,new_stops))
        return -1

    