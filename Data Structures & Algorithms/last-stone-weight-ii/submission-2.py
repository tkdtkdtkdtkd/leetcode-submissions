class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        res = -float("inf")
        half = sum(stones) // 2
        n=len(stones)
        # dp[(i,j)] represents if taking i elements sum j is possible
        dp=defaultdict(bool)
        dp[(0,0)]=True
        for i in range(1,n+1):
            for j in range(half+1):
                dp[(i,j)]=dp[(i-1,j)]
                if stones[i-1]<=j:
                    dp[(i,j)]=dp[(i-1,j)] or dp[(i-1,j-stones[i-1])]
        for j in range(half,-1,-1):
            if dp[(n,j)]:
                return sum(stones)-2*j 
