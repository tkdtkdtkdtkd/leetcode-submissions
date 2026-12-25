class Solution:
    def jump(self, nums: List[int]) -> int:
        n=len(nums)
        # if n==1: return 0
        # def helper(i):
        #     if i>=n-1: return 0
        #     if nums[i]==0: return float("inf")
        #     res=float("inf")
        #     end=min(n-1,i+nums[i])
        #     for j in range(i+1,end+1):
        #         res=min(res,1+helper(j))
        #     return res
        # return helper(0)

        dp=[1001]*n
        dp[-1]=0
        for i in range(n-2,-1,-1):
            if nums[i]==0:
                continue
            end=min(n-1,i+nums[i])
            for j in range(i+1,end+1):
                dp[i]=min(dp[i],1+dp[j])
        return dp[0]
