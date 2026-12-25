# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy=ListNode(next=head)
        group_prev=dummy
        while 1:
            kth_node=group_prev
            for _ in range(k):
                kth_node=kth_node.next
                if not kth_node: return dummy.next
            group_next=kth_node.next
            prev,cur=group_next,group_prev.next
            while cur!=group_next:
                temp=cur.next
                cur.next=prev
                prev=cur
                cur=temp
            temp=group_prev.next
            group_prev.next=kth_node
            group_prev=temp
        return dummy.next
