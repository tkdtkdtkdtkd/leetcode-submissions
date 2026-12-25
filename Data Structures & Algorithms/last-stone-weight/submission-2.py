class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        i=max(stones)
        bucket=[0]*(i+1)
        for stone in stones:
            bucket[stone]+=1
        while i>0:
            if bucket[i]==0:
                i-=1
                continue
            if bucket[i]%2==0:
                bucket[i]=0
                continue
            bucket[i]=1
            j=i-1
            while j>0 and bucket[j]==0:
                j-=1
            if j==0:
                return i
            bucket[i]=0
            bucket[j]-=1
            bucket[i-j]+=1
            i=max(i-j,j)
        return 0