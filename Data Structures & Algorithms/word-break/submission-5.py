class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n=len(s)
        cache=[None]*n
        def helper(i):
            if i==n:
                return True
            if cache[i] is not None: return cache[i]
            for word in wordDict:
                if s[i:i+len(word)]==word:
                    if helper(i+len(word)):
                        cache[i]=True
                        return cache[i]
            cache[i]=False
            return cache[i]
        return helper(0)

        dp=[False]*(n+1)
        dp[n]=True
        for i in range(n-1,-1,-1):
            for word in wordDict:
                if i+len(word)<len(s) and s[i:i+len(word)]==word:
                    if dp[i+len(word)]: dp[i]=True
        return True