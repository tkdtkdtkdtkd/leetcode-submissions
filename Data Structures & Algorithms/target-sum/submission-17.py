class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo={}
        def helper(i,cur_sum):
            if i==len(nums):
                return 1 if cur_sum==target else 0
            state=(i,cur_sum)
            if state in memo: return memo[state]
            memo[state]=helper(i+1,cur_sum+nums[i])+helper(i+1,cur_sum-nums[i])
            return memo[state]
        return helper(0,0)