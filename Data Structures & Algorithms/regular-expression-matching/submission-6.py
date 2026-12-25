class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        def helper(i,j):
            if j<0: return i<0
            if i>=0 and (p[j]=='.' or s[i]==p[j]): return helper(i-1,j-1)
            if p[j]=='*':
                res=helper(i,j-2)
                if i>=0 and (p[j-1] in (s[i],'.')):
                    res=res or helper(i-1,j)
                return res
            return False
        return helper(len(s)-1,len(p)-1)
