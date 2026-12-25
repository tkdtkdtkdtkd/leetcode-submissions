class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        count=Counter(nums)
        perm=[]
        def dfs():
            if len(perm)==len(nums):
                res.append(perm[::])
            for num in count:
                if count[num]>0:
                    perm.append(num)
                    count[num]-=1
                    dfs()
                    perm.pop()
                    count[num]+=1
        dfs()
        return res