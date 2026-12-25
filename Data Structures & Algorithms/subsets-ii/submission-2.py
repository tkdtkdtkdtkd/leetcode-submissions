class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        def backtrack(i,cur_subsets):
            if i==len(nums):
                res.append(cur_subsets[::])
                return
            cur_subsets.append(nums[i])
            backtrack(i+1,cur_subsets)
            cur_subsets.pop()
            while i+1<len(nums) and nums[i]==nums[i+1]: i+=1
            backtrack(i+1,cur_subsets)
        backtrack(0,[])
        return res