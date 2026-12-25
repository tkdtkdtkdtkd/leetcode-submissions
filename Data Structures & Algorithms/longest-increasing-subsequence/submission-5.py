class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp=[nums[0]]
        def bisect_left(arr,val):
            l,r=0,len(arr)-1
            while l<r:
                m=(l+r)//2
                if arr[m]>=val:
                    r=m
                else: l=m+1
            return r
        for i in range(1,len(nums)):
            if nums[i]>dp[-1]:
                dp.append(nums[i])
            else:
                dp[bisect_left(dp,nums[i])]=nums[i]
        return len(dp)