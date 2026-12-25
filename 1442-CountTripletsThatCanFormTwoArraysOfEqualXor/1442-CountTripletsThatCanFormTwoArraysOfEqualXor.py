# Last updated: 12/25/2026, 4:07:37 PM
class Solution:
    def countTriplets(self, arr: list[int]) -> int:
        count=defaultdict(int)
        total=defaultdict(int)
        count[0]=1
        prefix=0
        res=0
        for j,val in enumerate(arr):
            prefix^=val
            res+=count[prefix]*j-total[prefix]
            count[prefix]+=1
            total[prefix]+=j+1
        return res