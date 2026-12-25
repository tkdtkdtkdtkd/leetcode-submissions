class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        prev_end=intervals[0][1]
        res=0
        n=len(intervals)
        for i in range(1,n):
            if prev_end>intervals[i][0]:
                res+=1
            else: prev_end=intervals[i][1]
        return res