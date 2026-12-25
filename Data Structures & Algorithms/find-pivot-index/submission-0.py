class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix=[]
        pretotal=0
        for i in range(len(nums)):
            pretotal+=nums[i]
            prefix.append(pretotal)
        for i in range(len(nums)):
            if (prefix[i-1] if i else 0)==(prefix[-1]-prefix[i]):
                return i
        return -1