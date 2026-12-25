from functools import lru_cache

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = 0
        for num in nums:
            total += num
        if total % 2:
            return False
        half = total // 2

        @lru_cache(None)
        def backtrack(i, cur_sum):
            if cur_sum == half:
                return True
            if cur_sum > half or i == len(nums):
                return False
            return backtrack(i + 1, cur_sum) or backtrack(i + 1, cur_sum + nums[i])

        return backtrack(0, 0)
