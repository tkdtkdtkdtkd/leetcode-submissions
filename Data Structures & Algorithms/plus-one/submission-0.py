class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res=0
        for num in digits:
            res=res*10+num
        res+=1
        arr=[]
        while res:
            arr.append(res%10)
            res//=10
        arr.reverse()
        return arr
