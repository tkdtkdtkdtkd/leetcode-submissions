class Solution:
    def countSubstrings(self, s: str) -> int:
        t = ""
        for c in s:
            t += "#" + c
        t += "#"
        n = len(t)
        p = [1] * n
        l, r = -1, 0
        for i in range(n):
            p[i] = max(0, min(r - i, p[l + r - i]))
            while i - p[i] >= 0 and i + p[i] < n and t[i - p[i]] == t[i + p[i]]:
                p[i] += 1
            if i + p[i] > r:
                l = i - p[i]
                r = i + p[i]
        res=0
        for i in range(n):
            res+=p[i]//2
        return res