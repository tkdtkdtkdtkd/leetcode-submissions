class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        unique=set(s)
        pos={}
        for i,c in enumerate(s):
            if c not in pos:
                pos[c]=[i,i]
            else: pos[c][1]=i
        intervals=[]
        for s,e in pos.values():
            intervals.append([s,e])
        intervals.sort()
        merged=[intervals[0]]
        for curr in intervals[1:]:
            last_merged=merged[-1]
            if curr[0]<=last_merged[1]:
                last_merged[1]=max(last_merged[1],curr[1])
            else: merged.append(curr)
        res=[]
        for s,e in merged:
            res.append(e-s+1)
        return res