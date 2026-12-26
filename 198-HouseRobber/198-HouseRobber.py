# Last updated: 12/26/2026, 4:27:01 PM
class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1: return nums[0]
        dp2=nums[0]
        dp1=max(nums[0],nums[1])
        for i in range(2,n):
            dp0=max(nums[i]+dp2,dp1)
            dp1,dp2=dp0,dp1
        return dp1