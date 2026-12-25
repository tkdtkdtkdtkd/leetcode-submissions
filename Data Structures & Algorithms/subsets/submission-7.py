class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def helper(i, cur_set):
            res.append(cur_set[::])
            for j in range(i, len(nums)):
                cur_set.append(nums[j])
                helper(j + 1, cur_set)
                cur_set.pop()

        helper(0, [])
        return res
