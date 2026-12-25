class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        final_times={(i+1):float("inf") for i in range(n)}
        final_times[k]=0
        for _ in range(n-1):
            updated=False
            for u,v,t in times:
                if final_times[u]!=float("inf") and final_times[u]+t<final_times[v]:
                    final_times[v]=final_times[u]+t
                    updated=True
            if not updated: break
        res=0
        for t in final_times.values(): res=max(res,t)
        return res if res!=float("inf") else -1
