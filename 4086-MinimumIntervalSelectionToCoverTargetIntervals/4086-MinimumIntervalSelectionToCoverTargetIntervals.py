# Last updated: 12/25/2026, 4:04:37 PM
from typing import List

class Solution:
    def minSelection(self, availableIntervals: List[List[int]], targetIntervals: List[List[int]]) -> int:
        availableIntervals.sort(key=lambda x: x[0])
        targetIntervals.sort(key=lambda x: x[0])

        merged_targets = []
        for start, end in targetIntervals:
            if not merged_targets or merged_targets[-1][1] < start:
                merged_targets.append([start, end])
            else:
                merged_targets[-1][1] = max(merged_targets[-1][1], end)

        count = 0
        avail_idx = 0
        n = len(availableIntervals)
        covered_until=-float("inf")

        for l,r in merged_targets:
            while covered_until<r:
                farthest=covered_until
                while avail_idx<n and availableIntervals[avail_idx][0]<=max(l,covered_until):
                    farthest=max(farthest,availableIntervals[avail_idx][1])
                    avail_idx+=1
                if farthest<=covered_until: return -1
                count+=1
                covered_until=farthest
        return count