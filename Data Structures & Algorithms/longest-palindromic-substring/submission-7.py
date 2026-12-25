class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_len = 1
        res = s[0]
        n = len(s)

        def helper(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return r - l - 1

        for i in range(n):
            pal_len1, pal_len2 = helper(i, i), helper(i, i + 1) if i + 1 < n else 0
            if pal_len1 > res_len:
                res_len=pal_len1
                res = s[i - (res_len // 2) : i + (res_len + 1) // 2]
            if pal_len2 > res_len:
                res_len=pal_len2
                res = s[i - (res_len - 1) // 2 : i + 1 + (res_len // 2)]
        return res
