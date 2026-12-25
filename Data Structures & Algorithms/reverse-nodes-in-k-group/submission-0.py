# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            length += 1
            cur = cur.next
        dummy=ListNode(0,head)
        prev_tail=dummy
        cur=head
        for _ in range(length//k):
            tail=cur
            prev=None
            for _ in range(k):
                temp=cur.next
                cur.next=prev
                prev=cur
                cur=temp
            tail.next=cur
            prev_tail.next=prev
            prev_tail=tail
        return dummy.next