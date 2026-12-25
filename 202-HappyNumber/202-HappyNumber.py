# Last updated: 12/25/2026, 4:13:29 PM
class Solution:
    def isHappy(self, n: int) -> bool:
        def helper(n):
            res=0
            while n:
                res+=(n%10)**2
                n//=10
            return res
        vis=set()
        while 1:
            if n==1: return True
            if n in vis: return False
            vis.add(n)
            n=helper(n)
