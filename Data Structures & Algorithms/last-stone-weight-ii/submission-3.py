class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        res = -float("inf")
        half = sum(stones) // 2
        n=len(stones)
        # dp[(i,j)] represents if taking i elements sum j is possible
        dp=[False]*(half+1)
        dp[0]=True
        for stone in stones:
            for j in range(half,stone-1,-1):
                dp[j]=dp[j] or dp[j-stone]
        for j in range(half,-1,-1):
            if dp[j]:
                return sum(stones)-2*j 
