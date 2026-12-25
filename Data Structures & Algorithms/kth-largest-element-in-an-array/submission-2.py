class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k=len(nums)-k
        def partition(l,r):
            pivot=nums[r]
            i=l
            for j in range(l,r):
                if nums[j]<=pivot:
                    nums[j],nums[i]=nums[i],nums[j]
                    i+=1
            nums[i],nums[r]=nums[r],nums[i]
            return i
        def quickSelect(l,r):
            if l<=r:
                pi=partition(l,r)
                if pi==k:
                    return nums[pi]
                elif pi<k:
                    return quickSelect(pi+1,r)
                else:
                    return quickSelect(l,pi-1)
        return quickSelect(0,len(nums)-1)