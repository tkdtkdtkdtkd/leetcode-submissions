# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        cur = head
        nums = []
        while cur:
            nums.append(cur)
            cur = cur.next
        i, j = 0, len(nums) - 1
        while i < j:
            nums[i].next = nums[j]
            i += 1
            if i >= j:
                break
            nums[j].next = nums[i]
            j -= 1
        nums[i].next = None
