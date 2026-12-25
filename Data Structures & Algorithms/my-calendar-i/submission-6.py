class Tree:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.left = None
        self.right = None


class MyCalendar:
    def __init__(self):
        self.root = None

    def add(self, node, start, end):
        cur = node
        if end <= cur.start:
            if not cur.left:
                cur.left = Tree(start, end)
                return True
            return self.add(cur.left, start, end)
        elif start >= cur.end:
            if not cur.right:
                cur.right = Tree(start, end)
                return True
            return self.add(cur.right, start, end)
        else:
            return False

    def book(self, startTime: int, endTime: int) -> bool:
        if not self.root:
            self.root = Tree(startTime, endTime)
            return True
        return self.add(self.root,startTime,endTime)


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)
