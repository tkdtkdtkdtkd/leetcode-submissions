# Last updated: 12/25/2026, 4:17:55 PM
class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n==0: return 1.0
        if n==1: return x
        res=1
        power=n
        n=abs(n)
        while n:
            if n%2: res*=x
            x*=x
            n//=2
        return res if power>0 else 1/res