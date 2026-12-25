class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = 0
        for num in nums:
            total += num
        if total % 2:
            return False
        half = total // 2
        # dp[i][j] can we form the sum j with i elements
        n = len(nums)
        dp = [False] * (half + 1)

        dp[0] = True

        for i in range(1, len(nums) + 1):
            for j in range(half,-1,-1):
                if j - nums[i - 1] >= 0:
                    dp[j] = dp[j] or dp[j - nums[i - 1]]
        return dp[half]
