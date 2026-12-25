class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        n=len(nums)
        count=Counter(nums)
        perm=[]
        def bactrack():
            if len(perm)==len(nums):
                res.append(perm[:])
            for num in count:
                if count[num]>0:
                    perm.append(num)
                    count[num]-=1
                    bactrack()
                    perm.pop()
                    count[num]+=1
        bactrack()
        return res