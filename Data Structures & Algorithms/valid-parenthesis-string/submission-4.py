class Solution:
    def checkValidString(self, s: str) -> bool:
        n=len(s)
        cache=[[None]*(n+1) for _ in range(n)]
        def helper(i,open):
            if open<0: return False
            if i==len(s): return open==0
            if cache[i][open] is not None: return cache[i][open]
            if s[i]=='(': cache[i][open]=helper(i+1,open+1)
            elif s[i]==')': cache[i][open]=helper(i+1,open-1)
            else:
                cache[i][open]=helper(i+1,open+1) or helper(i+1,open-1) or helper(i+1,open)
            return cache[i][open]
        return helper(0,0)
