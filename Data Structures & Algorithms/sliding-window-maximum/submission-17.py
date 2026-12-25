class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        left,right=nums.copy(),nums.copy()
        for i in range(1,n):
            if i%k:
                left[i]=max(left[i-1],left[i])
            if (n-i-1)%k:
                right[n-i-1]=max(right[n-i-1],right[n-i])
        res=[-10001]*(n-k+1)
        for i in range(n-k+1):
            res[i]=max(left[i+k-1],right[i])
        return res