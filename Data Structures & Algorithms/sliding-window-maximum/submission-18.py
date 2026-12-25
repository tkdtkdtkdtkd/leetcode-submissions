class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        min_heap=[]
        res=[]
        for i,num in enumerate(nums):
            heapq.heappush(min_heap,(-num,i))
            while min_heap[0][1]<i-k+1:
                heapq.heappop(min_heap)
            if i>=k-1:
                res.append(-min_heap[0][0])
        return res
