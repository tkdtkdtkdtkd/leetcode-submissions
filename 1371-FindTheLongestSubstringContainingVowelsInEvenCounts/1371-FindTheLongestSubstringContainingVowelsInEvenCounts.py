# Last updated: 12/25/2026, 4:07:51 PM
class Solution:
    def findTheLongestSubstring(self, s: str) -> int:
        vowel_bit={'a':1<<0,'e':1<<1,'i':1<<2,'o':1<<3,'u':1<<4}
        first_seen={0:-1}
        mask=res=0
        for i,c in enumerate(s):
            if c in vowel_bit:
                mask^=vowel_bit[c]
            if mask in first_seen:
                res=max(res,i-first_seen[mask])
            else:
                first_seen[mask]=i
        return res