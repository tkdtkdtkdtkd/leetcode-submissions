class TreeNode:
    def __init__(self,start,end):
        self.start=start
        self.end=end
        self.left=None
        self.right=None

class MyCalendar:
    
    def __init__(self):
        self.root=None

    def insert(self,node,s,e):
        if e<=node.start:
            if not node.left:
                node.left=TreeNode(s,e)
                return True
            return self.insert(node.left,s,e)
        elif s>=node.end:
            if not node.right:
                node.right=TreeNode(s,e)
                return True
            return self.insert(node.right,s,e)
        else:
            return False

    def book(self, startTime: int, endTime: int) -> bool:
        if not self.root:
            self.root=TreeNode(startTime,endTime)
            return True
        return self.insert(self.root,startTime,endTime)

# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)