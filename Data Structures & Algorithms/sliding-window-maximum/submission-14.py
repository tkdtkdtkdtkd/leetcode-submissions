class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_heap=[]
        res=[]
        for i in range(len(nums)):
            while max_heap and max_heap[0][1]<i-k+1:
                heapq.heappop(max_heap)
            heapq.heappush(max_heap,(-nums[i],i))
            if i-k+1>=0:
                res.append(-max_heap[0][0])
        return res