class Solution:
    def minWindow(self, s: str, t: str) -> str:
        len_t,len_s=len(t),len(s)
        if len_t>len_s:
            return ""
        freq_t=Counter(t)
        window={}
        have,need=0,len(freq_t)
        res_len,res=float("inf"),""
        l=0
        for r,char in enumerate(s):
            window[char]=1+window.get(char,0)
            if char in freq_t and window[char]==freq_t[char]:
                have+=1
            while have==need:
                if (r-l+1)<res_len:
                    res_len=r-l+1
                    res=s[l:r+1]
                left_char=s[l]
                window[left_char]-=1
                if left_char in freq_t and window[left_char]<freq_t[left_char]:
                    have-=1
                l+=1
        return res
