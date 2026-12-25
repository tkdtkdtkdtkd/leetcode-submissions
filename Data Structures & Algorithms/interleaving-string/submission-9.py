class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        l1,l2,l3=len(s1),len(s2),len(s3)
        if l1+l2!=l3: return False
        cache=[[None]*(l2+1) for _ in range(l1+1)]
        def helper(i,j):
            if i==l1 and j==l2: return True
            if cache[i][j] is not None: return cache[i][j]
            k=i+j
            ans=False
            if i<l1 and s1[i]==s3[k]:
                ans=ans or helper(i+1,j)
            if j<l2 and s2[j]==s3[k]:
                ans=ans or helper(i,j+1)
            cache[i][j]=ans
            return cache[i][j]
        return helper(0,0)