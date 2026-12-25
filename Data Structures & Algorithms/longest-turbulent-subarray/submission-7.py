class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n=len(arr)
        dp=[[1]*n for _ in range(2)]
        res=1
        for i in range(1,n):
            if arr[i-1]<arr[i]:
                dp[0][i]=1+dp[1][i-1]
            elif arr[i-1]>arr[i]:
                dp[1][i]=1+dp[0][i-1]
            res=max(dp[0][i],dp[1][i],res)
        return res