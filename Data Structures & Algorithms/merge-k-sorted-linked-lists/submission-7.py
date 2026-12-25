# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        dummy = ListNode(0)
        cur = dummy
        minHeap = []
        for index, lst in enumerate(lists):
            if lst:
                heapq.heappush(minHeap, (lst.val, index, lst))
        counter = len(lists)
        while minHeap:
            val, index, node = heapq.heappop(minHeap)
            cur.next = node
            cur = cur.next
            if node.next:
                heapq.heappush(minHeap, (node.next.val, counter, node.next))
                counter += 1
        return dummy.next
