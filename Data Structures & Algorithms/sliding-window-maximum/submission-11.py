class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        max_heap=[]
        res=[]
        for i in range(n):
            while max_heap and max_heap[0][1]<i-k+1:
                heapq.heappop(max_heap)
            heapq.heappush(max_heap,(-nums[i],i))
            if i>=k-1:
                res.append(-max_heap[0][0])
        return res