class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        a = [ord(c) - ord("a") for c in s1]
        b = [ord(c) - ord("a") for c in s2]
        c1 = [0] * 26
        c2 = [0] * 26
        n1, n2 = len(s1), len(s2)
        for x in a:
            c1[x] += 1
        for x in b[:n1]:
            c2[x] += 1
        for r in range(n1, n2):
            if c1 == c2:
                return True
            c2[b[r]] += 1
            c2[b[r - n1]] -= 1
        return c1 == c2
