class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = 0
        for num in nums:
            total += num
        if total % 2:
            return False
        half = total // 2

        cache = [[None] * (half + 1) for _ in range(len(nums))]

        def backtrack(i, cur_sum):
            if cur_sum == half:
                return True
            if cur_sum > half or i == len(nums):
                return False
            if cache[i][cur_sum] is not None:
                return cache[i][cur_sum]

            res = backtrack(i + 1, cur_sum) or backtrack(i + 1, cur_sum + nums[i])
            cache[i][cur_sum]=res
            return res

        return backtrack(0, 0)
        
