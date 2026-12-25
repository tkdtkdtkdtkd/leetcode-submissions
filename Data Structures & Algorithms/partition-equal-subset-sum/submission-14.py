class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2: return False
        req=sum(nums)//2
        memo={}
        def helper(i,cur_sum):
            if cur_sum==req: return True
            if i==len(nums) or cur_sum>req: return False
            state=(i,cur_sum)
            if state in memo: return memo[state]
            memo[state]=helper(i+1,cur_sum+nums[i]) or helper(i+1,cur_sum)
            return memo[state]
        return helper(0,0)
