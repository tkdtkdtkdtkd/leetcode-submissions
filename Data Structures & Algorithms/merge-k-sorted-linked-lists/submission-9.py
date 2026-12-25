# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        minHeap=[]
        counter=0
        for node in lists:
            if node:
                heapq.heappush(minHeap,(node.val,counter,node))
                counter+=1
        dummy=ListNode(0)
        cur=dummy
        while minHeap:
            val,idx,node=heapq.heappop(minHeap)
            cur.next=node
            cur=cur.next
            if node.next:
                heapq.heappush(minHeap,(node.next.val,counter,node.next))
                counter+=1
        return dummy.next