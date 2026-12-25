class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res=[]
        n=len(nums)
        if n<2:
            return [nums]
        nums.sort()
        res.append(nums[::])
        while 1:
            i=n-2
            while i>=0 and nums[i]>=nums[i+1]:
                i-=1
            if i<0:
                break
            j=n-1
            while nums[j]<=nums[i]:
                j-=1
            nums[i],nums[j]=nums[j],nums[i]
            l,r=i+1,n-1
            while l<r:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1
            res.append(nums[::])
        return res