# Last updated: 12/25/2026, 4:07:22 PM
from functools import lru_cache
class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:
        n=len(s)
        def rle(count):
            if count==0: return 0
            if count==1: return 1
            if count<10: return 2
            if count<100: return 3
            return 4
        
        #i->pos in s, j->remaining chars to delete
        @lru_cache(None)
        def helper(i,rem):
            if (n-i)<=rem: return 0
            best=helper(i+1,rem-1) if rem>0 else 1e9
            same=0
            for j in range(i,n):
                if s[i]==s[j]: same+=1
                deleted=j-i+1-same
                if deleted>rem: break
                best=min(best,rle(same)+helper(j+1,rem-deleted))
            return best
        return helper(0,k)