class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        nums.sort()
        def dfs(i,curSum,subset):
            if not curSum:
                res.append(subset.copy())
                return
            for j in range(i,len(nums)):
                if curSum-nums[j]<0:
                    return
                subset.append(nums[j])
                dfs(j,curSum-nums[j],subset)
                subset.pop()
        dfs(0,target,[])
        return res