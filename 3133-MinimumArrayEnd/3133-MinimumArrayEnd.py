# Last updated: 12/25/2026, 4:05:01 PM
class Solution:
    def minEnd(self, n: int, x: int) -> int:
        n-=1
        i_x=i_n=0
        while (1<<i_n)<=n:
            while x>>i_x & 1: i_x+=1
            if n>>i_n & 1:
                x|=(1<<i_x)
            i_x+=1
            i_n+=1
        return x