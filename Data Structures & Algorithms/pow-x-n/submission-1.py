class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x==0: return x
        if n==0: return 1
        res=1
        p=n
        n=abs(n)
        while n:
            if n%2: res*=x
            x*=x
            n//=2
        return res if p>=0 else 1/res