# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.mergeSortHelper(pairs,0,len(pairs)-1)

    def mergeSortHelper(self,pairs:List[Pair],l:int,r:int)->List[Pair]:
        if l>=r:
            return pairs
        m=(l+r)//2
        self.mergeSortHelper(pairs,l,m)
        self.mergeSortHelper(pairs,m+1,r)
        self.merge(pairs,l,m,r)
        return pairs

    def merge(self,pairs:List[Pair],l:int,m:int,r:int)->None:
        L=pairs[l:m+1]
        R=pairs[m+1:r+1]
        i,j=0,0
        while i<len(L) and j<len(R):
            if L[i].key<=R[j].key:
                pairs[l]=L[i]
                i+=1
            else:
                pairs[l]=R[j]
                j+=1
            l+=1
        while i<len(L):
            pairs[l]=L[i]
            i+=1
            l+=1
        while j<len(R):
            pairs[l]=R[j]
            j+=1
            l+=1
