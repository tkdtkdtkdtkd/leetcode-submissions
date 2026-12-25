# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSortHelper(pairs,0,len(pairs)-1)
        return pairs

    def quickSortHelper(self, pairs:List[Pair],s:int,e:int)->None:
        if s>=e:
            return
        left=s
        for i in range(s,e):
            if(pairs[i].key<pairs[e].key):
                pairs[i],pairs[left]=pairs[left],pairs[i]
                left+=1
        pairs[left],pairs[e]=pairs[e],pairs[left]
        self.quickSortHelper(pairs,s,left-1)
        self.quickSortHelper(pairs,left+1,e)