class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=nums[0]
        curMin,curMax=1,1
        for num in nums:
            prevMin,prevMax=curMin,curMax
            curMax=max(num,num*prevMax,num*prevMin)
            curMin=min(num,num*prevMax,num*prevMin)
            res=max(res,curMax)
        return res