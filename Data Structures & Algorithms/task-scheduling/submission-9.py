class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cycles=0
        cooldown_q=deque()
        count=Counter(tasks)
        max_heap=[-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        while max_heap or cooldown_q:
            if cooldown_q and cooldown_q[0][1]<=cycles:
                remaining=cooldown_q.popleft()[0]
                heapq.heappush(max_heap,-remaining)
            if max_heap:
                remaining=-heapq.heappop(max_heap)
                remaining-=1
                cycles+=1
                if remaining>0:
                    cooldown_q.append((remaining,cycles+n))
            else:
                cycles=cooldown_q[0][1]
        return cycles