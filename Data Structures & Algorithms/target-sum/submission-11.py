class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if target > total or target < -total:
            return 0
            
        # dp[j] represents the number of ways to make sum (j - total)
        dp = [0] * (total * 2 + 1)
        dp[total] = 1
        
        for num in nums:
            next_dp = [0] * (total * 2 + 1)
            for j in range(0, total * 2 + 1):
                # Subtracting num
                if j - num >= 0:
                    next_dp[j] += dp[j-num]
                # Adding num
                if j + num < total * 2 + 1:
                    next_dp[j] += dp[j+num]
            dp = next_dp

        return dp[target + total]