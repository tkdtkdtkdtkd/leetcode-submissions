# Last updated: 12/25/2026, 4:13:33 PM
class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        while left<right:
            right&=right-1
        return right