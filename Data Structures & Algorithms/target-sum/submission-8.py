class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if target > total or target < -total:
            return 0
        n = len(nums)
        dp = [[0] * (total * 2 + 1) for _ in range(n + 1)]
        # dp[i][j] number of ways you can make sum j-total using first i elements
        dp[0][total] = 1
        for i in range(1, n + 1):
            for j in range(0, 2 * total + 1):
                if j - nums[i - 1] >= 0:
                    dp[i][j] += dp[i - 1][j - nums[i - 1]]
            for j in range(2 * total + 1,-1,-1):
                if j + nums[i - 1] < total * 2 + 1:
                    dp[i][j] += dp[i - 1][j + nums[i - 1]]

        return dp[n][target+total]
