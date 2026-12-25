class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        threshold*=k
        cur_sum=sum(arr[:k])
        res=0
        for r in range(k,len(arr)):
            if cur_sum>=threshold:
                res+=1
            cur_sum+=arr[r]-arr[r-k]
        if cur_sum>=threshold:
            res+=1
        return res