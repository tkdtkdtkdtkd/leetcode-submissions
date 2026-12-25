# Last updated: 12/25/2026, 4:06:45 PM
class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        nums = []
        i = 0
        while 3**i <= n:
            nums.append(3**i)
            i+=1
        memo = {}

        def helper(i, cur_sum):
            if cur_sum > n:
                return False
            if cur_sum == n:
                return True
            if i == len(nums):
                return False
            state = (i, cur_sum)
            if state in memo:
                return memo[state]
            memo[state] = helper(i + 1, cur_sum + nums[i]) or helper(i + 1, cur_sum)
            return memo[state]

        return helper(0, 0)
