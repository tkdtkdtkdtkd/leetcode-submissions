from bisect import bisect_left

class Solution:
    def primeSubOperation(self, nums: List[int]) -> bool:
        n=max(nums)
        is_prime=[True]*(n)
        if n>0: is_prime[0]=False
        if n>1: is_prime[1]=False
        for i in range(2,int(n**0.5)+1):
            if is_prime[i]:
                for multiple in range(i*i,n,i):
                    is_prime[multiple]=False
        primes=[i for i,val in enumerate(is_prime) if val]
        prev=0
        for num in nums:
            idx=bisect_left(primes,num-prev)-1
            p=primes[idx] if idx>=0 else 0
            if num-p<=prev: return False
            prev=num-p
        return True

