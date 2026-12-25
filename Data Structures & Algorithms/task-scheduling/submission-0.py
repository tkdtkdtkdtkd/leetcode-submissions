class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        max_heap=[(-freq,task_name) for task_name,freq in count.items()]
        heapq.heapify(max_heap)
        cycles=0
        q=deque()
        while 1:
            if q and cycles>=q[0][1]:
                task,time=q.popleft()
                heapq.heappush(max_heap,(-count[task],task))
            if max_heap:
                freq,task=heapq.heappop(max_heap)
                count[task]-=1
                if count[task]>0:
                    q.append((task,cycles+n+1))
                cycles+=1
            elif not max_heap and q:
                cycles=q[0][1]
            if not max_heap and not q:
                return cycles
  