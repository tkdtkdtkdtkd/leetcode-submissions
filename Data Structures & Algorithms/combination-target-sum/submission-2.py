class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        def dfs(i,curSum,subset):
            if i>=len(nums) or curSum<0:
                return
            if curSum==0:
                res.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i,curSum-nums[i],subset)
            subset.pop()
            dfs(i+1,curSum,subset)
        dfs(0,target,[])
        return res