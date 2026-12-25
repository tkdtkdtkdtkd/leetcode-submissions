class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums)
        cache = [[-1] * n for _ in range(n)]

        def helper(l, r):
            if l > r:
                return 0
            if cache[l][r] != -1:
                return cache[l][r]
            res = 0
            for i in range(l, r + 1):
                res = max(
                    res,
                    helper(l, i - 1)
                    + helper(i + 1, r)
                    + (
                        (nums[l - 1] if l - 1 >= 0 else 1)
                        * nums[i]
                        * (nums[r + 1] if r + 1 < n else 1)
                    ),
                )
            cache[l][r] = res
            return cache[l][r]

        # return helper(0, n - 1)

        dp=[[0]*n for _ in range(n)]
        for l in range(n-1,-1,-1):
            for r in range(l,n):
                for i in range(l,r+1):
                    left_part=dp[l][i-1] if i-1>=0 else 0
                    right_part=dp[i+1][r] if i+1<n else 0
                    left_num=nums[l-1] if l-1>=0 else 1
                    right_num=nums[r+1] if r+1<n else 1
                    dp[l][r]=max(dp[l][r],left_part+right_part+left_num*nums[i]*right_num)
        return dp[0][n-1]


