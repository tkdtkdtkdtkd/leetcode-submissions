class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        count=0
        if nums[0]==1:
            count=1
        res=0
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]==1:
                count+=1
                res=max(res,count)
            elif nums[i]==1 and nums[i-1]!=1:
                count=1
                res=max(res,count)
            else:
                count=0
        return res