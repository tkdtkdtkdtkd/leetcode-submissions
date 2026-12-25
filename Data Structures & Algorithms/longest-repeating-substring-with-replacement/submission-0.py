class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = res = max_f = 0
        count = [0] * 26
        for r in range(len(s)):
            count[ord(s[r]) - ord("A")] += 1
            if count[ord(s[r]) - ord("A")] > max_f:
                max_f = count[ord(s[r]) - ord("A")]
            to_replace = (r - l + 1) - max_f
            while r - l + 1 - max_f > k:
                count[ord(s[l]) - ord("A")] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
