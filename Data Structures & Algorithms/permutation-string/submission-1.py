class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts1=Counter(s1)
        k=len(s1)
        counts2=Counter(s2[:k])
        if counts1==counts2:
            return True
        for r in range(k,len(s2)):
            counts2[s2[r]]=1+counts2.get(s2[r],0)
            counts2[s2[r-k]]-=1
            if counts1==counts2:
                return True
        return False