class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(cost)>sum(gas): return -1
        n=len(gas)
        surplus=[gas[i]-cost[i] for i in range(n)]
        curr=0
        res=0
        for i in range(n):
            curr+=surplus[i]
            if curr<0:
                curr=0
                res=(i+1)
        return res
            