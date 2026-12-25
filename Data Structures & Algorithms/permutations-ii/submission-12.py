class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        vis=[False]*len(nums)
        nums.sort()
        res=[]
        def backtrack(path):
            if len(path)==len(nums):
                res.append(path.copy())
                return
            for i in range(len(nums)):
                if vis[i] or (i>0 and nums[i]==nums[i-1] and not vis[i-1]):
                    continue
                path.append(nums[i])
                vis[i]=True
                backtrack(path)
                path.pop()
                vis[i]=False
        backtrack([])
        return res