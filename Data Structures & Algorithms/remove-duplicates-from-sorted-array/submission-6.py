class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l,r=0,0
        while r<len(nums):
            count=1
            while r+1<len(nums) and nums[r]==nums[r+1]:
                r+=1
                count+=1
            nums[l]=nums[r]
            r+=1
            l+=1
        return l