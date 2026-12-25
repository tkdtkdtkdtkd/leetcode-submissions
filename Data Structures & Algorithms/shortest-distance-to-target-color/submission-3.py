from bisect import bisect_left,bisect_right

class Solution:
    def shortestDistanceColor(self, colors: List[int], queries: List[List[int]]) -> List[int]:
        n=len(colors)
        res=[]
        color_map=defaultdict(list)
        for i,c in enumerate(colors):
            color_map[c].append(i)
        for i,c in queries:
            if c not in color_map: res.append(-1)
            else:
                right_idx=bisect_right(color_map[c],i)
                left_val,right_val=color_map[c][right_idx-1],color_map[c][right_idx] if right_idx<len(color_map[c]) else 1e9
                res.append(min(abs(i-left_val),abs(right_val-i)))
        return res