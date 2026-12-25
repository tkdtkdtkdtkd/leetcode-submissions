class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res=1
        l=0
        count={}
        max_f=1
        for r in range(len(s)):
            count[s[r]]=1+count.get(s[r],0)
            if count[s[r]]>max_f:
                max_f=count[s[r]]
            while r-l+1-max_f>k:
                count[s[l]]-=1
                l+=1
            res=max(res,r-l+1)
        return res
            