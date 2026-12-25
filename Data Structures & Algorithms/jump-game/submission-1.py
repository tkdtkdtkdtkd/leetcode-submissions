class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n=len(nums)
        cache=[None]*n
        def helper(i):
            if i==0:
                return True
            if cache[i] is not None: return cache[i]
            for j in range(i-1,-1,-1):
                if j+nums[j]>=i:
                    cache[i]=helper(j)
                    return cache[i]
            cache[i]=False
            return cache[i]
        return helper(n-1)