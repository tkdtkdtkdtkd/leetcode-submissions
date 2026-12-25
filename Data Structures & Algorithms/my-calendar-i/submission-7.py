class MyCalendar:
    
    def __init__(self):
        self.times=[]

    def book(self, startTime: int, endTime: int) -> bool:
        for s,e in self.times:
            if not (startTime>=e or endTime<=s):
                return False
        self.times.append((startTime,endTime))
        return True


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)