class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=Counter(nums)
        buckets=[[] for _ in range(len(nums)+1)]
        for num in count:
            freq=count[num]
            buckets[freq].append(num)
        res=[]
        for i in range(len(nums),0,-1):
            if buckets[i]:
                for num in buckets[i]:
                    if len(res)<k:
                        res.append(num)
                    else:
                        return res
        return res