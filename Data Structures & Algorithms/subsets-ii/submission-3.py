class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        def backtrack(i,cur_subsets):
            res.append(cur_subsets[::])
            for j in range(i,len(nums)):
                if j>i and nums[j]==nums[j-1]:
                    continue
                cur_subsets.append(nums[j])
                backtrack(j+1,cur_subsets)
                cur_subsets.pop()
        backtrack(0,[])
        return res