class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res=1
        l=0
        r,prev=1,""
        while r < len(arr):
            if arr[r-1]<arr[r] and prev!="<":
                res=max(res,r-l+1)
                r+=1
                prev="<"
            elif arr[r-1]>arr[r] and prev!=">":
                res=max(res,r-l+1)
                r+=1
                prev=">"
            else:
                l=r if arr[r-1]==arr[r] else r-1
                r=r+1 if arr[r-1]==arr[r] else r
                prev=""
        return res