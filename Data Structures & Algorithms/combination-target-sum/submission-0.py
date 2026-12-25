class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        def dfs(i,curSum,subset):
            if curSum<0 or i>=len(nums):
                return
            if curSum==0:
                res.append(subset.copy())
                return
            dfs(i+1,curSum,subset)
            subset.append(nums[i])
            dfs(i,curSum-nums[i],subset)
            subset.pop()
        dfs(0,target,[])
        return res