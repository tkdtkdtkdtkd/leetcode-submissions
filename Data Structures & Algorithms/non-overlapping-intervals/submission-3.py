class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res=0
        prev_end=intervals[0][1]
        n=len(intervals)
        for i in range(1,n):
            if intervals[i][0]>=prev_end:
                prev_end=intervals[i][1]
            else:
                prev_end=min(prev_end,intervals[i][1])
                res+=1
        return res