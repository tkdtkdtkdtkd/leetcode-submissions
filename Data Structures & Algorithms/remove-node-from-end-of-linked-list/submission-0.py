# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur=head
        length=0
        while cur:
            length+=1
            cur=cur.next
        if length==n:
            temp=head.next
            head.next=None
            return temp
        cur=head
        for _ in range(length-n-1):
            cur=cur.next
        to_remove=cur.next
        cur.next=to_remove.next
        return head