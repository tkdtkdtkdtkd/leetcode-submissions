# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        q=deque()
        if not root:
            return False
        q.append((root,targetSum-root.val))
        while q:
            for _ in range(len(q)):
                cur,curSum=q.popleft()
                if not cur.left and not cur.right and not curSum:
                    return True
                if cur.left:
                    q.append((cur.left,curSum-cur.left.val))
                if cur.right:
                    q.append((cur.right,curSum-cur.right.val))
        return False