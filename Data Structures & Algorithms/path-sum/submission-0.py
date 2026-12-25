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
        def dfs(root,sum):
            if not root:
                return
            if sum==targetSum and not root.left and not root.right:
                return True
            leftbool=rightbool=False
            if root.left:
                leftbool=dfs(root.left,sum+root.left.val)
            if leftbool:
                return True
            if root.right:
                rightbool=dfs(root.right,sum+root.right.val)
            return leftbool or rightbool
        return dfs(root,root.val)