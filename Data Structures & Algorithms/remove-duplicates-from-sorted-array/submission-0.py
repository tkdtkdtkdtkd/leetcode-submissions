class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        temp=sorted(list(set(nums)))
        nums[:]=temp
        return len(nums)