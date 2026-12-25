class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_len = 1
        res_start = 0
        n = len(s)

        def helper(l, r):
            nonlocal res_start,res_len
            while l >= 0 and r < n and s[l] == s[r]:
                if (r - l + 1) > res_len:
                    res_len = r - l + 1
                    res_start = l
                l -= 1
                r += 1
            return r - l - 1

        for i in range(n):
            helper(i, i)
            helper(i, i + 1)
        return s[res_start:res_start+res_len]
