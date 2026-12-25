# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False
        q=deque()
        q.append((root,targetSum-root.val))
        while q:
            cur,target=q.popleft()
            if not cur.left and not cur.right and target==0:
                return True
            if cur.left:
                q.append((cur.left,target-cur.left.val))
            if cur.right:
                q.append((cur.right,target-cur.right.val))
        return False