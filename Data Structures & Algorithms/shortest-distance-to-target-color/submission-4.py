from bisect import bisect_left,bisect_right

class Solution:
    def shortestDistanceColor(self, colors: List[int], queries: List[List[int]]) -> List[int]:
        n=len(colors)
        dist=[[n+1]*n for _ in range(3)]
        l2r=[-1,-1,-1]
        for i,col in enumerate(colors):
            l2r[col-1]=i
            for c in range(3):
                if l2r[c]!=-1:
                    dist[c][i]=i-l2r[c]
        r2l=[-1,-1,-1]
        for i in range(n-1,-1,-1):
            r2l[colors[i]-1]=i
            for c in range(3):
                if r2l[c]!=-1:
                    dist[c][i]=min(r2l[c]-i,dist[c][i])
        return [dist[c-1][i] if dist[c-1][i]!=n+1 else -1 for i,c in queries ]