class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        left=nums.copy()
        right=nums.copy()
        for i in range(1,n):
            if i%k:
                left[i]=max(left[i-1],left[i])
            if (n-1-i)%k:
                right[n-1-i]=max(right[n-i],right[n-1-i])
        res=[0]*(n-k+1)
        for i in range(n-k+1):
            res[i]=max(right[i],left[i+k-1])
        return res