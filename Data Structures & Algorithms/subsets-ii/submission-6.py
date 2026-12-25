class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        n=len(nums)
        def backtrack(i,cur_subs):
            res.append(cur_subs[:])
            for j in range(i,n):
                if j>i and nums[j]==nums[j-1]: continue
                cur_subs.append(nums[j])
                backtrack(j+1,cur_subs)
                cur_subs.pop()
        backtrack(0,[])
        return res