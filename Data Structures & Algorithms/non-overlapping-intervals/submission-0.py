class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        prev_end=intervals[0][1]
        reduce=0
        for interval in intervals[1:]:
            if prev_end>interval[0]:
                prev_end=min(prev_end,interval[1])
                reduce+=1
            else:
                prev_end=interval[1]
        return reduce
