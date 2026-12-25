class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist=[[float("inf")]*(n+1) for _ in range(n+1)]
        for i in range(1,n+1):
            dist[i][i]=0
        for u,v,t in times:
            dist[u][v]=t
        for mid in range(1,n+1):
            for i in range(1,n+1):
                for j in range(1,n+1):
                    if dist[i][mid]!=float("inf") and dist[mid][j]!=float("inf"):
                        dist[i][j]=min(dist[i][j],dist[i][mid]+dist[mid][j])
        res=0
        for end in range(1,n+1):
            if dist[k][end]==float("inf"):
                return -1
            res=max(res,dist[k][end])
        return res