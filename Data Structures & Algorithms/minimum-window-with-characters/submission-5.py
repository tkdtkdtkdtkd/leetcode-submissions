class Solution:
    def minWindow(self, s: str, t: str) -> str:
        len_s, len_t = len(s), len(t)
        if len_t > len_s:
            return ""
        freq_t = Counter(t)
        window = {}
        have, need = 0, len(freq_t)
        l = 0
        res_len, res = float("inf"), ""
        for r, char in enumerate(s):
            window[char] = 1 + window.get(char, 0)
            if char in freq_t and window[char] == freq_t[char]:
                have += 1
            while have == need:
                if r - l + 1 < res_len:
                    res_len = r - l + 1
                    res = s[l : l + res_len]
                window[s[l]] -= 1
                if s[l] in freq_t and window[s[l]] < freq_t[s[l]]:
                    have -= 1
                l += 1
        return res
