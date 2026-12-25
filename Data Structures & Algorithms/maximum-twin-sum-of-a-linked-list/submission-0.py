# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        cur=head
        nums=[]
        while cur:
            nums.append(cur.val)
            cur=cur.next
        res=-float("inf")
        for i in range(len(nums)//2):
            res=max(res,nums[i]+nums[len(nums)-1-i])
        return res