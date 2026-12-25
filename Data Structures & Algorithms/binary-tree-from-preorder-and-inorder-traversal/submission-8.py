# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preIdx=0
        inorder_map={val:idx for idx,val in enumerate(inorder)}
        def dfs(l,r):
            if l>r:
                return
            nonlocal preIdx
            root_val=preorder[preIdx]
            preIdx+=1
            root=TreeNode(root_val)
            m=inorder_map[root_val]
            root.left=dfs(l,m-1)
            root.right=dfs(m+1,r)
            return root
        return dfs(0,len(preorder)-1)