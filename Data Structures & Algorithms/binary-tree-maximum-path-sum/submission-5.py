# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = -float("inf")

        def dfs(root):
            nonlocal res
            if not root:
                return 0
            if not root.left and not root.right:
                res = max(res, root.val)
                return max(root.val, 0)
            left, right = max(dfs(root.left), 0), max(dfs(root.right), 0)
            res = max(res, root.val + left + right)
            return root.val + max(left, right)

        dfs(root)
        return res
