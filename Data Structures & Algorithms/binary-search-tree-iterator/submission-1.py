# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        if root:
            self.stack.append((root,False))

    def next(self) -> int:
        while self.stack:
            cur, visited = self.stack.pop()
            if visited:
                return cur.val
            else:
                if cur.right:
                    self.stack.append((cur.right, False))
                self.stack.append((cur, True))
                if cur.left:
                    self.stack.append((cur.left, False))

    def hasNext(self) -> bool:
        return bool(self.stack)


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
