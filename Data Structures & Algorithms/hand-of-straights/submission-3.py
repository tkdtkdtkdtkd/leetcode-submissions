class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize!=0: return False
        count=Counter(hand)
        min_heap=list(count.keys())
        heapq.heapify(min_heap)
        while min_heap:
            smallest=min_heap[0]
            if count[smallest]<=0:
                heapq.heappop(min_heap)
                continue
            for card in range(smallest+1,smallest+groupSize):
                if count[card]<count[smallest]:
                    return False
                count[card]-=count[smallest]
            count[smallest]=0
        return True