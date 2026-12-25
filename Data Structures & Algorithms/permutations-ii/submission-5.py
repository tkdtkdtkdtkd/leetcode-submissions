class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        mask=0
        nums.sort()
        def backtrack(path):
            nonlocal mask
            if len(path)==len(nums):
                res.append(path[:])
                return
            for i in range(len(nums)):
                if mask & (1<<i) or (i>0 and nums[i]==nums[i-1] and not (mask & (1<<(i-1)))):
                    continue
                path.append(nums[i])
                mask ^= (1<<i)
                backtrack(path)
                path.pop()
                mask ^= (1<<i)
        backtrack([])
        return res