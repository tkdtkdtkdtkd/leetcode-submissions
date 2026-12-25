class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        max_heap=[-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        cooldown_q = deque()
        cycles = 0
        while max_heap or cooldown_q:
            if cooldown_q and cooldown_q[0][1] <= cycles:
                heapq.heappush(max_heap, -cooldown_q.popleft()[0])
            if max_heap:
                remaining = -heapq.heappop(max_heap)
                cycles += 1
                remaining -= 1
                if remaining:
                    cooldown_q.append((remaining, cycles + n))
            else:
                cycles = cooldown_q[0][1]
        return cycles
