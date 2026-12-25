# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head: return
        fast,slow=head,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        prev,cur=None,slow.next
        slow.next=None
        while cur:
            temp=cur.next
            cur.next=prev
            prev=cur
            cur=temp
        cur=head
        while prev:
            temp1=cur.next
            temp2=prev.next
            cur.next=prev
            prev.next=temp1
            prev=temp2
            cur=temp1
        