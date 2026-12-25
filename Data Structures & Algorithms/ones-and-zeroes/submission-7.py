class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        memo={}
        def backtrack(i,rem_m,rem_n):
            if i==len(strs):
                return 0
            state=(i,rem_m,rem_n)
            if state in memo: return memo[state]
            best=backtrack(i+1,rem_m,rem_n)
            z,o=strs[i].count('0'),strs[i].count('1')
            if z<=rem_m and o<=rem_n:
                best=max(best,1+backtrack(i+1,rem_m-z,rem_n-o))
            memo[state]=best
            return best
        return backtrack(0,m,n)