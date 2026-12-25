class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        count=Counter(nums)
        def dfs(perm):
            if len(perm)==len(nums):
                res.append(perm.copy())
                return
            for num in count:
                if count[num]>0:
                    perm.append(num)
                    count[num]-=1
                    dfs(perm)
                    perm.pop()
                    count[num]+=1
        dfs([])
        return res