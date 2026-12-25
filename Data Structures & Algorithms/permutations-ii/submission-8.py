class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        n=len(nums)
        def bactrack(i):
            if i==len(nums):
                res.append(nums[:])
            for j in range(i,len(nums)):
                if j>i and nums[j]==nums[i]: continue
                nums[i],nums[j]=nums[j],nums[i]
                bactrack(i+1)
            for j in range(n-1,i,-1):
                nums[j],nums[i]=nums[i],nums[j]
        nums.sort()
        bactrack(0)
        return res