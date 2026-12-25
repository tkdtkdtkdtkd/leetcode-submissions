class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n=len(nums)
        def helper(i):
            if i==0: return True
            for j in range(i-1,-1,-1):
                if j+nums[j]>=i:
                    return helper(j)
            return False
        return helper(n-1)