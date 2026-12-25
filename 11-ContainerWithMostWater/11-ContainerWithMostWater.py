# Last updated: 12/25/2026, 4:19:21 PM
class Solution:
    def maxArea(self, height: list[int]) -> int:
        l,r=0,len(height)-1
        res=0
        while l<r:
            res=max(min(height[l],height[r])*(r-l),res)
            if height[l]>height[r]: r-=1
            elif height[l]<height[r]: l+=1
            else:
                l+=1
                r-=1
        return res