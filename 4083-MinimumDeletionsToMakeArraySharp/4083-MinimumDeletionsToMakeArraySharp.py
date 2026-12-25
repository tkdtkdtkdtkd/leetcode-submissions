# Last updated: 12/25/2026, 4:04:19 PM
class Solution:
    def minDeletions(self, nums: list[int]) -> int:
        n=len(nums)
        if n<=1: return 0
        res=0
        for i in range(1,n):
            if nums[i]==nums[i-1]: res+=1
        return res