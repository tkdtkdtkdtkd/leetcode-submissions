class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        max_heap=[-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        q=deque()
        cycles=0
        while max_heap or q:
            if q and q[0][1]<=cycles:
                heapq.heappush(max_heap,-q.popleft()[0])
            if max_heap:
                cycles+=1
                remaining=-1-heapq.heappop(max_heap)
                if remaining>0:
                    q.append((remaining,cycles+n))
            else:
                cycles=q[0][1]
        return cycles