class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2: return False
        req=sum(nums)//2
        dp=[False]*(req+1)
        dp[0]=True
        for num in nums:
            for j in range(req,num-1,-1):
                dp[j]=dp[j] or dp[j-num]
                if dp[req]: return True
        return dp[req]
        
