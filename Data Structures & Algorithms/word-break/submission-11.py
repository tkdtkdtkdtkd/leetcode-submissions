class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        def dfs(i):
            if i==len(s): return True
            for word in wordDict:
                if i+len(word)<=len(s) and s[i:i+len(word)]==word:
                    if dfs(i+len(word)): return True
            return False
        #return dfs(0)

        n=len(s)
        dp=[False]*(n+1)
        dp[n]=True
        for i in range(n-1,-1,-1):
            for word in wordDict:
                if i+len(word)<=len(s) and s[i:i+len(word)]==word:
                    if dp[i+len(word)]:
                        dp[i]=True
        return dp[0]