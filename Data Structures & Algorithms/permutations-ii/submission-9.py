class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        visited=[False]*len(nums)
        def backtrack(path):
            if len(path)==len(nums):
                res.append(path.copy())
                return
            for i in range(len(nums)):
                if visited[i] or (i>0 and nums[i]==nums[i-1] and not visited[i-1]): continue
                path.append(nums[i])
                visited[i]=True
                backtrack(path)
                path.pop()
                visited[i]=False
        backtrack([])
        return res