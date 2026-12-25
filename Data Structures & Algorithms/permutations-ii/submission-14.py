class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        count=Counter(nums)
        path=[]
        res=[]
        def dfs():
            if len(path)==n:
                res.append(path.copy())
                return
            for num in count:
                if count[num]>0:
                    count[num]-=1
                    path.append(num)
                    dfs()
                    count[num]+=1
                    path.pop()
        dfs()
        return res