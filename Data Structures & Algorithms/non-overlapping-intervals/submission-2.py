class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        n=len(intervals)
        dp=[1]*n
        def bs(r,val):
            l=0
            while l<r:
                m=(l+r)//2
                if intervals[m][1]>val: r=m
                else: l=m+1
            return r
        for i in range(1,n):
            idx=bs(i,intervals[i][0])
            dp[i]=dp[i-1]
            if idx!=0: dp[i]=max(dp[i],1+dp[idx-1])
        return n-dp[n-1]