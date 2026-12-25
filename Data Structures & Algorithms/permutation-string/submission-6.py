class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1,n2=len(s1),len(s2)
        if n1>n2: return False
        t1=[ord(c)-ord('a') for c in s1]
        t2=[ord(c)-ord('a') for c in s2]
        c1,c2=[0]*26,[0]*26
        for n in t1:
            c1[n]+=1
        for i in range(len(t2)):
            c2[t2[i]]+=1
            if i>=n1-1:
                if c1==c2:
                    return True
                c2[t2[i-n1+1]]-=1
        return False