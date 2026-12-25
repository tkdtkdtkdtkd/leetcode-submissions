class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        candidates.sort()
        def combine(i,cur_sum,comb):
            if cur_sum==target:
                res.append(comb.copy())
                return
            if cur_sum>target:
                return
            for j in range(i,len(candidates)):
                if j>i and candidates[j-1]==candidates[j]:
                    continue
                cur_sum+=candidates[j]
                comb.append(candidates[j])
                combine(j+1,cur_sum,comb)
                cur_sum-=candidates[j]
                comb.pop()
        combine(0,0,[])
        return res