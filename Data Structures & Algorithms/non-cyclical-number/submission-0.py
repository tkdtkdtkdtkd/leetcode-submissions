class Solution:
    def isHappy(self, n: int) -> bool:
        vis = set()

        def helper(n):
            res = 0
            while n:
                res += (n % 10) * (n % 10)
                n //= 10
            return res

        while 1:
            if n == 1:
                return True
            if n in vis:
                return False
            vis.add(n)
            n = helper(n)
