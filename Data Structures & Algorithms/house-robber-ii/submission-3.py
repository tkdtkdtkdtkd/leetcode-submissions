class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1=rob2=0
        for num in nums[:-1]:
            rob3=max(num+rob1,rob2)
            rob1=rob2
            rob2=rob3
        res=rob2
        rob1=rob2=0
        for num in nums[1:]:
            rob3=max(num+rob1,rob2)
            rob1=rob2
            rob2=rob3
        return max(res,rob2,nums[0])