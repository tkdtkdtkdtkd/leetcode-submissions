class Solution:
    def checkValidString(self, s: str) -> bool:
        cmin=cmax=0
        for c in s:
            if c=='(':
                cmin+=1
                cmax+=1
            elif c==')':
                cmin-=1
                cmax-=1
            else:
                cmin-=1
                cmax+=1
            if cmin<0: cmin=0
            if cmax<0: return False
        return cmin==0