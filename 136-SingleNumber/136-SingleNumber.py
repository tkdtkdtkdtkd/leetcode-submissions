# Last updated: 12/25/2026, 4:15:18 PM
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res=0
        for num in nums: res^=num
        return res