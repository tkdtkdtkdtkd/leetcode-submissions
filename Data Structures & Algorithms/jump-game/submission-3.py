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
        # return helper(n-1)

        dp=[False]*n
        dp[0]=True
        for i in range(1,n):
            for j in range(0,i):
                if j+nums[j]>=i:
                    dp[i]=dp[j]
        

        goal=n-1
        for i in range(n-2,-1,-1):
            if i+nums[i]>=goal:
                goal=i
        return goal==0