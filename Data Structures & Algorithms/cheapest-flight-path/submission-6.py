class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices={v:float("inf") for v in range(n)}
        prices[src]=0
        for _ in range(k+1):
            updated=False
            temp=prices.copy()
            for u,v,w in flights:
                if prices[u]!=float("inf") and temp[v]>prices[u]+w:
                    temp[v]=prices[u]+w
                    updated=True
            if not updated: break
            prices=temp
        return prices[dst] if prices[dst]!=float("inf") else -1