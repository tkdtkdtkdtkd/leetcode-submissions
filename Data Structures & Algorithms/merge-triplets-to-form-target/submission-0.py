class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        if target in triplets: return True
        x,y,z=target
        p1,p2,p3=0,0,0
        for triplet in triplets:
            a,b,c=triplet
            if a>x or b>y or c>z: continue
            if a==x: a=1
            elif a<x: a=0
            if b==y: b=1
            elif b<y: b=0
            if c==z: c=1
            elif c<z: c=0
            p1=p1 or a
            p2=p2 or b
            p3=p3 or c
        return p1==p2==p3==1