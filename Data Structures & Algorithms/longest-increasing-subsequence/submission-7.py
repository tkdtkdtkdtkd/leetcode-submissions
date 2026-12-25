class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n=len(nums)
        def dfs(i):
            best=1
            for j in range(i+1,n):
                if nums[j]>nums[i]:
                    best=max(best,1+dfs(j))
            return best
        #return max(dfs(i) for i in range(n))

        dp=[1]*n
        for i in range(n-2,-1,-1):
            for j in range(i+1,n):
                if nums[j]>nums[i]:
                    dp[i]=max(dp[i],1+dp[j])
        return max(dp)