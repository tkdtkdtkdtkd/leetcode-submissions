# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res=[]
        q=deque([root])
        while q:
            cur=q.popleft()
            if not cur:
                res.append('#')
            else:
                res.append(str(cur.val))
                q.append(cur.left)
                q.append(cur.right)
        return ','.join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data=='#': return None
        vals=data.split(',')
        i=0
        root=TreeNode(int(vals[i]))
        i+=1
        q=deque([root])
        while q:
            cur=q.popleft()
            if vals[i]!='#':
                cur.left=TreeNode(int(vals[i]))
                q.append(cur.left)
            i+=1
            if vals[i]!='#':
                cur.right=TreeNode(int(vals[i]))
                q.append(cur.right)
            i+=1
        return root

