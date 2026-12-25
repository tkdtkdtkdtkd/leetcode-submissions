class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        memo={}
        def helper(l,r):
            if l==r:
                return 1
            if l>r:
                return 0
            state=(l,r)
            if state in memo:
                return memo[state]
            if s[l]==s[r]:
                memo[state]=2+helper(l+1,r-1)
            else:
                memo[state]=max(helper(l+1,r),helper(l,r-1))
            return memo[state]
        return helper(0,len(s)-1)