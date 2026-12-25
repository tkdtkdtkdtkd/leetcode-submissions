# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preorder_idx=0
        inorder_map={val:idx for idx,val in enumerate(inorder)}
        def helper(l,r):
            if l>r:
                return None
            nonlocal preorder_idx
            m=inorder_map[preorder[preorder_idx]]
            root=TreeNode(preorder[preorder_idx])
            preorder_idx+=1
            root.left=helper(l,m-1)
            root.right=helper(m+1,r)
            return root
        return helper(0,len(preorder)-1)