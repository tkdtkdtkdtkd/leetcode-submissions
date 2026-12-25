# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow,fast=head,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        prev,cur=None,slow
        while cur:
            temp=cur.next
            cur.next=prev
            prev=cur
            cur=temp
        first,second=head,prev
        res=0
        while second:
            res=max(first.val+second.val,res)
            first,second=first.next,second.next
        return res