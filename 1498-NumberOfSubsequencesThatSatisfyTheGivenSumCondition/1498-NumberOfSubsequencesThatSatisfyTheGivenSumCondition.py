# Last updated: 12/25/2026, 4:07:26 PM
class Solution:
    def numSubseq(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        l, r = 0, n - 1
        res = 0
        mod = 10**9 + 7
        pow2 = [1] * n
        for i in range(1, n):
            pow2[i] = (pow2[i - 1] * 2) % mod
        while l <= r:
            if nums[l] + nums[r] <= target:
                res = (res + pow2[r - l]) % mod
                l += 1
            else:
                r -= 1
        return res
