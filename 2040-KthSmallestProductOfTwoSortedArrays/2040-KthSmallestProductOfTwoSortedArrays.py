# Last updated: 12/25/2026, 4:06:27 PM
class Solution:
    def kthSmallestProduct(self, nums1: list[int], nums2: list[int], k: int) -> int:
        if len(nums2)<len(nums1):
            nums1,nums2=nums2,nums1
        l,r=-10**10,10**10
        def compute(val):
            total=0
            for a in nums1:
                if a<0:
                    b,r=divmod(val,a)
                    b+=1 if r!=0 else 0
                    total+=len(nums2)-bisect_left(nums2,b)
                elif a>0:
                    b,r=divmod(val,a)
                    total+=bisect_right(nums2,b)
                elif val>=0:
                    total+=len(nums2)
            return total
        while l<r:
            m=(l+r)//2
            if compute(m)>=k:
                r=m
            else:
                l=m+1
        return r