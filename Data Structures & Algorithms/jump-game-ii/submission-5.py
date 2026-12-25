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

        dp=[0]*n
        for i in range(n-2,-1,-1):
            if nums[i]==0:
                dp[i]=float("inf")
                continue
            res=float("inf")
            end=min(n-1,i+nums[i])
            for j in range(i+1,end+1):
                res=min(res,1+dp[j])
            dp[i]=res
        return dp[0]
