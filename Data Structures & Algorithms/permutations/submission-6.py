class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        mask=0

        def backtrack(path):
            nonlocal mask
            if len(path) == len(nums):
                res.append(path[::])
                return
            for i in range(len(nums)):
                if (mask & (1<<i)):
                    continue
                path.append(nums[i])
                mask|= (1<<i)
                backtrack(path)
                path.pop()
                mask&= ~(1<<i)

        backtrack([])
        return res
