class Node:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.left = None
        self.right = None


class MyCalendar:
    def __init__(self):
        self.root = None

    def insert(self, start, end, node):
        if start >= node.end:
            if not node.right:
                node.right = Node(start, end)
                return True
            else:
                return self.insert(start, end, node.right)
        elif end <= node.start:
            if not node.left:
                node.left = Node(start, end)
                return True
            else:
                return self.insert(start, end, node.left)
        else:
            return False

    def book(self, startTime: int, endTime: int) -> bool:
        if not self.root:
            self.root = Node(startTime, endTime)
            return True
        return self.insert(startTime, endTime, self.root)


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)
