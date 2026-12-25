# Last updated: 12/25/2026, 4:13:24 PM
class Solution:
    def countPrimes(self, n: int) -> int:
        if n<=2: return 0
        is_prime=[True]*n
        is_prime[0]=is_prime[1]=False
        for p in range(2,int(n**0.5)+1):
            if is_prime[p]:
                for i in range(p*p,n,p):
                    is_prime[i]=False
        return is_prime.count(True)
        
