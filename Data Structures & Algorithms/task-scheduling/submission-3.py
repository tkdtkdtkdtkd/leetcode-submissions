class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = [0] * 26
        for task in tasks:
            i = ord(task) - ord("A")
            count[i] += 1
        count.sort()
        max_f = count[25]
        max_freq_tasks=0
        for i in range(25,-1,-1):
            if count[i]==max_f:
                max_freq_tasks+=1
        return max(len(tasks),(max_f-1)*(n+1)+max_freq_tasks)