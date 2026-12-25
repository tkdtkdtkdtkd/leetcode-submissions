# Last updated: 12/25/2026, 4:18:18 PM
class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        l,r=0,n-1
        left_max,right_max=height[l],height[r]
        res=0
        while l<r:
            left_max=max(left_max,height[l])
            right_max=max(right_max,height[r])
            if left_max<right_max:
                res+=left_max-height[l]
                l+=1
            else:
                res+=right_max-height[r]
                r-=1
        return res