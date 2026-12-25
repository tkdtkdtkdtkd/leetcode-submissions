class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=Counter(nums)
        min_heap=[]
        for num in count:
            min_heap.append((count[num],num))
        heapq.heapify(min_heap)
        while len(min_heap)>k:
            heapq.heappop(min_heap)
        return [num for freq,num in min_heap]