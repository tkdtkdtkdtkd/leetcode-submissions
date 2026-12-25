class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def helper(i, cur_set):
            if i >= len(nums):
                res.append(cur_set.copy())
                return
            cur_set.append(nums[i])
            helper(i + 1, cur_set)
            cur_set.pop()
            helper(i + 1, cur_set)

        cur_set = []
        helper(0, cur_set)
        return res
