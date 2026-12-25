"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        n=len(intervals)
        if n<2: return n
        starting_times=sorted([interval.start for interval in intervals])
        ending_times=sorted([interval.end for interval in intervals])
        s,e=0,0
        ongoing,res=0,0
        while s<n:
            if starting_times[s]<ending_times[e]:
                s+=1
                ongoing+=1
            else:
                ongoing-=1
                e+=1
            res=max(ongoing,res)
        return res
