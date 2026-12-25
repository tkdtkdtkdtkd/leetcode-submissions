class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        n=len(capital)
        idxs=sorted(list(range(n)),key=lambda i:capital[i])
        max_heap=[]
        i=0
        for _ in range(k):
            while i<n and capital[idxs[i]]<=w:
                heapq.heappush(max_heap,-profits[idxs[i]])
                i+=1
            if not max_heap:
                return w
            w-=heapq.heappop(max_heap)
        return w