class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        farthest=0
        start=0
        last_idx={c:i for i,c in enumerate(s)}
        res=[]
        for i,c in enumerate(s):
            farthest=max(farthest,last_idx[c])
            if i==farthest:
                res.append(i-start+1)
                start=i+1
        return res
