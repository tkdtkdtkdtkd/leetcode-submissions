class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        def backtrack(i,cur_subs):
            res.append(cur_subs.copy())
            for j in range(i,len(nums)):
                if j>i and nums[j]==nums[j-1]: continue
                cur_subs.append(nums[j])
                backtrack(j+1,cur_subs)
                cur_subs.pop()
        backtrack(0,[])
        return res