from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r=1,max(piles)
        while l<=r:
            m=(l+r)//2
            hours=0
            for pile in piles:
                hours+=ceil(pile/m)
            if hours>h:
                l=m+1
            else:
                r=m-1
        return l
