class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        cur_sum = 0
        l = 0
        max_l, max_r = 0, 0
        for r in range(len(nums)):
            if cur_sum < 0:
                cur_sum = 0
                l = r
            cur_sum += nums[r]
            if max_sum < cur_sum:
                max_sum = cur_sum
                max_l, max_r = l, r
        return sum(nums[max_l : max_r + 1])
