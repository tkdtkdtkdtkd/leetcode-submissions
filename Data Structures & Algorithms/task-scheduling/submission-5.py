class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=[0]*26
        for task in tasks:
            count[ord(task)-ord('A')]+=1
        count.sort()
        max_f=count[25]
        idle=(max_f-1)*n
        for c in count[:-1]:
            idle-=min(c,max_f-1)
        if idle>0: return len(tasks)+idle
        else: return len(tasks)