# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or k==1: return head
        cur=head
        for _ in range(k):
            if not cur: return head
            cur=cur.next
        prev=self.reverseKGroup(cur,k)
        cur=head
        for _ in range(k):
            temp=cur.next
            cur.next=prev
            prev=cur
            cur=temp
        return prev   