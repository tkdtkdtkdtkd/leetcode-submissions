class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, part = [], []

        def is_palindrome(x):
            l, r = 0, len(x) - 1
            while l < r:
                if x[l] != x[r]:
                    return False
                l += 1
                r -= 1
            return True

        def backtrack(i):
            if i == len(s):
                res.append(part.copy())
            for j in range(i, len(s)):
                if is_palindrome(s[i : j + 1]):
                    part.append(s[i : j + 1])
                    backtrack(j + 1)
                    part.pop()

        backtrack(0)
        return res
