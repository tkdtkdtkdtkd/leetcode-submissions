class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        res=[]
        def dfs(i):
            if i==n:
                res.append(nums.copy())
                return
            for j in range(i,n):
                if j>i and nums[j]==nums[i]: continue
                nums[j],nums[i]=nums[i],nums[j]
                dfs(i+1)
            for j in range(n-1,i,-1):
                nums[j],nums[i]=nums[i],nums[j]
        dfs(0)
        return res
