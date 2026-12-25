class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res,cur_subset=[],[]
        def helper(i,cur_subset):
            if i>=len(nums):
                res.append(cur_subset.copy())
                return
            cur_subset.append(nums[i])
            helper(i+1,cur_subset)
            cur_subset.pop()
            while i+1<len(nums) and nums[i]==nums[i+1]: i+=1
            helper(i+1,cur_subset)
        helper(0,cur_subset)
        return res