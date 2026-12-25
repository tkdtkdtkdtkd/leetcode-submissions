class Event:
    def __init__(self,start,end):
        self.start=start
        self.end=end
        self.left=None
        self.right=None

class MyCalendar:
    
    def __init__(self):
        self.events=None

    def book(self, startTime: int, endTime: int) -> bool:
        root=self.events
        if not self.events:
            self.events=Event(startTime,endTime)
            return True
        while 1:
            if root.end<=startTime:
                if not root.left:
                    root.left=Event(startTime,endTime)
                    return True
                else: root=root.left
            elif root.start>=endTime:
                if not root.right:
                    root.right=Event(startTime,endTime)
                    return True
                else: root=root.right
            else: return False


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)