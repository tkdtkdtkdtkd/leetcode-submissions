class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res=[]
        n=len(nums)
        nums.sort()
        def backtrack(i,cur_subs):
            if i==n:
                res.append(cur_subs[:])
                return
            cur_subs.append(nums[i])
            backtrack(i+1,cur_subs)
            cur_subs.pop()
            while i+1<n and nums[i]==nums[i+1]: i+=1
            backtrack(i+1,cur_subs)
        backtrack(0,[])
        return res