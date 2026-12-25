class Solution:
    def countBits(self, n: int) -> List[int]:
        power=1
        res=[0]*(n+1)
        for i in range(1,n+1):
            if i==power*2:
                power=power*2
            res[i]=1+res[i-power]
        return res