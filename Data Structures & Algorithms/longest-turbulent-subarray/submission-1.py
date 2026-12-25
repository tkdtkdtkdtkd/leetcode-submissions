class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        if len(arr) == 1:
            return res
        l = 0
        # greater = 0 if reset, 1 if greater, 2 if smaller
        greater = 0
        for r in range(1, len(arr)):
            if greater == 0:
                if arr[r] > arr[r - 1]:
                    greater = 1
                    l=r-1
                elif arr[r] < arr[r - 1]:
                    greater = 2
                    l=r-1
                else:
                    greater = 0
                    l = r
            elif greater == 1:
                if arr[r] >= arr[r - 1]:
                    if arr[r] > arr[r - 1]:
                        greater = 1
                        l=r-1
                    else:
                        greater = 0
                        l=r
                else:
                    greater = 2
            else:
                if arr[r] <= arr[r - 1]:
                    if arr[r] < arr[r - 1]:
                        greater = 2
                        l=r-1
                    else:
                        greater = 0
                        l=r
                else:
                    greater = 1
            res = max(r - l + 1, res)
        return res
