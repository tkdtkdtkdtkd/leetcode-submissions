class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        elif n==2:
            return max(nums[0],nums[1])
        dp = [0] * n
        prevv = nums[0]
        prev = max(nums[0], nums[1])
        curr=0
        for i in range(2, n):
            curr = max(prev, nums[i] + prevv)
            prevv=prev
            prev=curr
        return curr
