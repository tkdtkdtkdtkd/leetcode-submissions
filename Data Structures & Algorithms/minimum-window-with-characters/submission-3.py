class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq_t=Counter(t)
        need,have=len(freq_t),0
        l=0
        window={}
        res_len,res_start=float("inf"),l
        for r in range(len(s)):
            window[s[r]]=1+window.get(s[r],0)
            if window.get(s[r],0)==freq_t.get(s[r],0):
                have+=1
            while r-l+1>=need and have==need:
                if r-l+1<res_len:
                    res_len=r-l+1
                    res_start=l
                window[s[l]]-=1
                if window[s[l]]<freq_t.get(s[l],0):
                    have-=1
                l+=1
        return s[res_start:res_start+res_len] if not res_len==float("inf") else ""