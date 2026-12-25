# Last updated: 12/25/2026, 4:05:44 PM
class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        req_bits=num2.bit_count()
        have_bits=num1.bit_count()
        req=req_bits-have_bits
        if req>0:
            for _ in range(req):
                num1|=(num1+1)
        if req<0:
            req*=-1
            for _ in range(req):
                num1&=(num1-1)
        return num1
