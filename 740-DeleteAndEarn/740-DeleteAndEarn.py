# Last updated: 12/26/2026, 4:25:53 PM
class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        max_val=max(nums)
        points=[0]*(max_val+1)
        for num in nums:
            points[num]+=num
        dp2=dp1=0
        for total in points:
            dp0=max(dp2+total,dp1)
            dp1,dp2=dp0,dp1
        return dp1