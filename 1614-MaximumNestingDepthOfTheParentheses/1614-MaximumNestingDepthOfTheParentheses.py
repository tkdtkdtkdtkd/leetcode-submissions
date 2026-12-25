# Last updated: 12/25/2026, 4:07:05 PM
class Solution:
    def maxDepth(self, s: str) -> int:
        res=cnt=0
        for c in s:
            if c=='(':
                cnt+=1
            elif c==')':
                cnt-=1
            res=max(res,cnt)
        return res