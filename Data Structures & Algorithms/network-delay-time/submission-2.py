class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        final_times=[float("inf")]*(n+1)
        final_times[k]=0
        for _ in range(n-1):
            for u,v,t in times:
                if final_times[u]==float("inf"): continue
                final_times[v]=min(final_times[u]+t,final_times[v])
        val=max(final_times[1:])
        return -1 if val==float("inf") else val
        