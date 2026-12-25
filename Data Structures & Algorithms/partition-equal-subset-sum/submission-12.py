class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        half = total // 2
        # dp[i][j] can we form the sum j with i elements
        dp = 1 << 0
        for num in nums:
            dp = dp | dp << num
        return (dp & (1 << half)) != 0
