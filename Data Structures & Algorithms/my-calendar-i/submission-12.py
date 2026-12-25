class MyCalendar:
    
    def __init__(self):
        self.events=[]

    def book(self, startTime: int, endTime: int) -> bool:
        for other_events_start,other_events_end in self.events:
            if not (startTime>=other_events_end or endTime<=other_events_start): return False
        self.events.append((startTime,endTime))
        return True


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)