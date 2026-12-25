# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [0,True]
            right,left=dfs(root.right),dfs(root.left)
            height=1+max(right[0],left[0])
            if abs(right[0]-left[0])<2 and right[1] and left[1]:
                return [height,True]
            else:
                return [height,False]
        return dfs(root)[1]