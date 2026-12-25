# Last updated: 12/25/2026, 4:05:03 PM
class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        if k==0:
            return 1
        cur_or=0
        l=0
        bit_count=[0]*32
        def update(x,delta):
            nonlocal cur_or
            for i in range(32):
                if (x>>i)&1:
                    bit_count[i]+=delta
                    if delta>0:
                        cur_or|=(1<<i)
                    if delta<0 and bit_count[i]==0:
                        cur_or&=~(1<<i)
        n=len(nums)
        res=n+1
        for r,num in enumerate(nums):
            update(num,1)
            while l<=r and cur_or>=k:
                res=min(res,r-l+1)
                update(nums[l],-1)
                l+=1
        return res if res!=n+1 else -1