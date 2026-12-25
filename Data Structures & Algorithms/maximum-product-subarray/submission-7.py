class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=nums[0]
        curMin,curMax=1,1
        for num in nums:
            prevMin,prevMax=curMin,curMax
            curMin=min(num,prevMin*num,prevMax*num)
            curMax=max(num,prevMin*num,prevMax*num)
            res=max(res,curMax)
        return res