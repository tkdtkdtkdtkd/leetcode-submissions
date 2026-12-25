class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=[0]*26
        for task in tasks:
            i=ord(task)-ord('A')
            count[i]+=1
        count.sort()
        max_f=count[25]
        idle=(max_f-1)*n
        for c in count[:25]:
            idle-=min(max_f-1,c)
        return len(tasks)+max(idle,0)
        