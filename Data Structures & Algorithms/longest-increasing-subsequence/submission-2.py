class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache=[[-1]*len(nums) for _ in range(len(nums)+1)]
        def helper(i,j):
            if i==len(nums):
                return 0
            if cache[i][j]!=-1: return cache[i][j]
            res=helper(i+1,j)
            if j==-1 or nums[i]>nums[j]:
                res=max(res,1+helper(i+1,i))
            cache[i][j]=res
            return res
        # return helper(0,-1)

        n=len(nums)
        dp=[[0]*(n+1) for _ in range(n+1)]
        for i in range(n-1,-1,-1):
            for j in range(i-1,-2,-1):
                dp[i][j+1]=dp[i+1][j+1]
                if j==-1 or nums[i]>nums[j]:
                    dp[i][j+1]=max(dp[i][j+1],1+dp[i+1][i+1])
        return dp[0][0]