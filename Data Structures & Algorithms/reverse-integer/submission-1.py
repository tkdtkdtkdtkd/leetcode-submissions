class Solution:
    def reverse(self, x: int) -> int:
        res=0
        temp=x
        x=abs(x)
        while x:
            res=res*10+(x%10)
            x//=10
            if not (-(1<<31)<=res<=(1<<31)): return 0
        if temp<0: res*=-1
        if not (-(1<<31)<=res<(1<<31)): return 0
        return res