class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache=[[-1]*len(nums) for _ in range(len(nums)+1)]
        def helper(i,j):
            if i==len(nums):
                return 0
            if cache[i][j]!=-1: return cache[i][j]
            res=helper(i+1,j)
            if j==-1 or nums[i]>nums[j]:
                res=max(res,1+helper(i+1,i))
            cache[i][j]=res
            return res
        return helper(0,-1)