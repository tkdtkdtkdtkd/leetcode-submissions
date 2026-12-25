class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n=len(arr)
        dp=[[1]*2 for _ in range(n)]
        res=1
        for i in range(1,n):
            if arr[i-1]<arr[i]:
                dp[i][0]=dp[i-1][1]+1
            elif arr[i-1]>arr[i]:
                dp[i][1]=dp[i-1][0]+1
            res=max(dp[i][0],dp[i][1],res)
        return res