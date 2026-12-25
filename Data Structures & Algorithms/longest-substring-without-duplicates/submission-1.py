class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_map={}
        l=0
        res=0
        for r in range(len(s)):
            c=s[r]
            if c in hash_map:
                l=max(l,hash_map[c]+1)
                for i in range(l,hash_map[c]+1):
                    del hash_map[s[i]]
            hash_map[c]=r
            res=max(res,r-l+1)
        return res