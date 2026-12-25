class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1=sorted(s1)
        k=len(s1)
        for r in range(len(s2)):
            if sorted(s2[r:min(r+k,len(s2))])==s1:
                return True
        return False