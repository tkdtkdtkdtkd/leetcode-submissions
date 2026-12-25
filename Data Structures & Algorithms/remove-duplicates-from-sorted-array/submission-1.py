class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 1
        l=1
        for r in range(1,len(nums)):
            if nums[r]!=nums[l-1]:
                nums[l]=nums[r]
                l+=1
        return l