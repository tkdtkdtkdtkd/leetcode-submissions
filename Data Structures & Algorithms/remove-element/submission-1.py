class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n,i=len(nums),0
        while i<n:
            if nums[i]==val:
                n-=1
                nums[i],nums[n]=nums[n],nums[i]
            else:
                i+=1
        return n