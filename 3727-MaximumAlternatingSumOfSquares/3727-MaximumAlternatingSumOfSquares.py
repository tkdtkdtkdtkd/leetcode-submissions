# Last updated: 12/25/2026, 4:04:16 PM
class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        nums=[-num if num<0 else num for num in nums]
        nums.sort()
        res=0
        n=len(nums)
        for i in range(n):
            if i>(n//2-1): res+=nums[i]*nums[i]
            else: res-=nums[i]*nums[i]
        return res