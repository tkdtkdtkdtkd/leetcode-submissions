class Solution:
    def reverse(self, x: int) -> int:
        temp=x
        x=abs(x)
        res=int(str(x)[::-1])
        if temp<0: res*=-1
        if not (-(1<<31)<=res<(1<<31)): return 0
        return res