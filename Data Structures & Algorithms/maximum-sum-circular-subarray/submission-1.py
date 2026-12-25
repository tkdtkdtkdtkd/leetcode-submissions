class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        max_sum = min_sum = nums[0]
        cur_sum_max = cur_sum_min = 0
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            cur_sum_max = max(cur_sum_max, 0)
            cur_sum_max += nums[i]
            max_sum = max(max_sum, cur_sum_max)

            cur_sum_min = min(cur_sum_min, 0)
            cur_sum_min += nums[i]
            min_sum = min(min_sum, cur_sum_min)
        return max(max_sum, max(nums) if total==min_sum else total - min_sum )