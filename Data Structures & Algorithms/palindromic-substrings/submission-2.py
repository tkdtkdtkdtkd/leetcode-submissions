class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        t = ["^"]
        for c in s:
            t.extend(["#", c])
        t.extend(["#", "$"])
        n = len(t)
        p = [0] * n
        c = r = 0
        for i in range(1, n - 1):
            m = c * 2 - i
            if i < r:
                p[i] = min(r - i, p[m])
            while t[i + p[i] + 1] == t[i - p[i] - 1]:
                p[i] += 1
            res+=(p[i]+1)//2
            if i + p[i] > r:
                r = i + p[i]
                c = i
        return res
