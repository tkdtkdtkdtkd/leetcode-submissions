class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def helper(i):
            if i==len(nums):
                return [[]]
            res=[]
            perms=helper(i+1)
            for perm in perms:
                for j in range(len(perm)+1):
                    perm_copy=perm.copy()
                    perm_copy.insert(j,nums[i])
                    res.append(perm_copy)
            return res
        #return helper(0)

        perms=[[]]
        for num in nums:
            next_perms=[]
            for perm in perms:
                for j in range(len(perm)+1):
                    perm_copy=perm.copy()
                    perm_copy.insert(j,num)
                    next_perms.append(perm_copy)
            perms=next_perms
        return perms