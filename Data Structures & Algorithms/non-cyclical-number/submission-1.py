class Solution:
    def isHappy(self, n: int) -> bool:

        def helper(n):
            res = 0
            while n:
                res += (n % 10) * (n % 10)
                n //= 10
            return res

        slow,fast=n,helper(n)
        while slow!=fast:
            fast=helper(helper(fast))
            slow=helper(slow)
        return fast==1