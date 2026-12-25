class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n = len(arr)
        prev = ""
        res = 1
        l, r = 0, 1
        while r < n:
            if arr[r - 1] < arr[r] and prev != "<":
                res = max(res, r - l + 1)
                prev = "<"
                r+=1
            elif arr[r - 1] > arr[r] and prev != ">":
                res = max(res, r - l + 1)
                prev = ">"
                r+=1
            else:
                prev = ""
                r = r + 1 if arr[r - 1] == arr[r] else r
                l = r - 1
        return res
