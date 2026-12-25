class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        maxHeap = [(-num, idx) for idx, num in enumerate(nums[:k])]
        heapq.heapify(maxHeap)
        res.append((-maxHeap[0][0]))
        for r in range(k, len(nums)):
            
            while maxHeap and maxHeap[0][1] <= r - k:
                heapq.heappop(maxHeap)
            heapq.heappush(maxHeap, (-nums[r], r))
            res.append((-maxHeap[0][0]))
        return res
