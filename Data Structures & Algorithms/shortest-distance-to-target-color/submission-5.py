from bisect import bisect_left,bisect_right

class Solution:
    def shortestDistanceColor(self, colors: List[int], queries: List[List[int]]) -> List[int]:
        pos=defaultdict(list)
        for i,c in enumerate(colors):
            pos[c].append(i)
        ans=[]
        for i,c in queries:
            if c not in pos:
                ans.append(-1)
                continue
            k=bisect_left(pos[c],i)
            best=float("inf")
            if k>0: best=min(best,i-pos[c][k-1])
            if k<len(pos[c]): best=min(best,pos[c][k]-i)
            ans.append(best)
        return ans