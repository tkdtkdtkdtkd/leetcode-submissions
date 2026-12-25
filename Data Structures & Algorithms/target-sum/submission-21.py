class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total=sum(nums)
        if abs(target)>total or (target+total)%2 or target+total<0: return 0
        req=(total+target)//2
        dp=[0]*(req+1)
        dp[0]=1
        for num in nums:
            for j in range(req,num-1,-1):
                dp[j]=dp[j]+dp[j-num]
        return dp[req]