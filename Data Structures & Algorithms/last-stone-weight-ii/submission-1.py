class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        res = -float("inf")
        half = sum(stones) // 2
        dp = {}

        def backtrack(i, cur_sum):
            nonlocal res
            if cur_sum > half:
                dp[(i, cur_sum)] = res
                return res
            if i == len(stones):
                res = max(res, cur_sum)
                dp[(i, cur_sum)] = res
                return res
            if (i, cur_sum) in dp:
                return dp[(i, cur_sum)]
            dp[(i, cur_sum)] = max(backtrack(i + 1, cur_sum), backtrack(i + 1, cur_sum + stones[i]))
            return dp[(i, cur_sum)]

        
        return sum(stones) - 2 * backtrack(0, 0)
