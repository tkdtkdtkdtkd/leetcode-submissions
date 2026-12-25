"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        cur=head
        while cur:
            temp=cur.next
            cur.next=Node(cur.val)
            cur.next.next=temp
            cur=temp
        cur=head
        while cur:
            if cur.random:
                cur.next.random=cur.random.next
            cur=cur.next.next
        cur,new_head=head,head.next
        while cur:
            copy=cur.next
            cur.next=copy.next
            if copy.next:
                copy.next=copy.next.next
            cur=cur.next
        return new_head