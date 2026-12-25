class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total=sum(nums)
        cache=[[-1]*(total*2+1) for _ in range(len(nums))]
        def backtrack(i, cur_sum):
            if i == len(nums):
                return 1 if cur_sum == target else 0
            if cache[i][cur_sum+total]!=-1: return cache[i][cur_sum+total]
            cache[i][cur_sum+total]=backtrack(i + 1, cur_sum + nums[i]) + backtrack(i + 1, cur_sum - nums[i])
            return cache[i][cur_sum+total]

        return backtrack(0, 0)
