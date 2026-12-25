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
        dp = [[False] * (half + 1) for _ in range(n + 1)]

        for i in range(n + 1):
            dp[i][0] = True

        for i in range(1, len(nums)+1):
            for j in range(half + 1):
                dp[i][j] = dp[i - 1][j]
                if j - nums[i-1] >= 0:
                    dp[i][j] = dp[i][j] or dp[i - 1][j - nums[i-1]]
        return dp[n][half]
