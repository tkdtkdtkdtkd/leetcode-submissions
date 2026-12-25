class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l=0
        q=deque()
        res=[]
        for r in range(len(nums)):
            while q and nums[r]>nums[q[-1]]:
                q.pop()
            q.append(r)
            if q[0]<l:
                q.popleft()
            if r-l+1==k:
                res.append(nums[q[0]])
                l+=1
        return res