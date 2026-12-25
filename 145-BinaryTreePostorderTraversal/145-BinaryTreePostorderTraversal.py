# Last updated: 12/25/2026, 4:14:52 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        if not root: return []
        res,stack=[],[(root,False)]
        while stack:
            cur,visited=stack.pop()
            if visited:
                res.append(cur.val)
            else:
                stack.append((cur,True))
                if cur.right: stack.append((cur.right,False))
                if cur.left: stack.append((cur.left,False))
        return res
