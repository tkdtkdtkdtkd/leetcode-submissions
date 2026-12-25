class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False
        A = [ord(c) - ord("a") for c in s1]
        B = [ord(c) - ord("a") for c in s2]
        c1, c2 = [0] * 26, [0] * 26
        for x in A:
            c1[x] += 1
        for x in B[:n1]:
            c2[x] += 1
        for r in range(n1, n2):
            if c1 == c2:
                return True
            c2[B[r]] += 1
            c2[B[r - n1]] -= 1
        return c1 == c2
