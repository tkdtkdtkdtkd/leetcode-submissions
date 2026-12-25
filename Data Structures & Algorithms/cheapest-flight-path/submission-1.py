class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices=[float("inf")]*n
        prices[src]=0
        for _ in range(k+1):
            temp_prices=prices.copy()
            for u,v,p in flights:
                if prices[u]==float("inf"): continue
                temp_prices[v]=min(prices[u]+p,temp_prices[v])
            prices=temp_prices
        return prices[dst] if prices[dst]!=float("inf") else -1
        
