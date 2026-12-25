class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2: return False
        req=sum(nums)//2
        dp=1
        for num in nums: dp=dp | dp<<num
        return (dp & (1<<req))!=0