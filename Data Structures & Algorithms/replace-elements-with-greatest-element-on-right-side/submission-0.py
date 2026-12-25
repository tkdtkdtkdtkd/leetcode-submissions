class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n=len(arr)
        if n==1:
            return [-1]
        greatest=arr[-1]
        for i in range(len(arr)-2,-1,-1):
            temp=arr[i]
            arr[i]=greatest
            greatest=max(temp,greatest)
        arr[-1]=-1
        return arr