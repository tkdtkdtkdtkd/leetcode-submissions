# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        def merge(l1,l2):
            dummy=ListNode(0)
            cur=dummy
            while l1 and l2:
                if l1.val<=l2.val:
                    cur.next=l1
                    l1=l1.next
                else:
                    cur.next=l2
                    l2=l2.next
                cur=cur.next
            cur.next=l1 if l1 else l2
            return dummy.next
        
        while len(lists)>1:
            merged=[]
            for i in range(0,len(lists),2):
                merged.append(merge(lists[i],lists[i+1] if i+1<len(lists) else None))
            lists=merged
        return lists[0] 