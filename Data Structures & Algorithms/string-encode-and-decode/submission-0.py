class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res=""
        for s in strs:
            res+=str(len(s))+'#'+s
        return res

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        i=0
        res=[]
        while i<len(s):
            num=""
            while i<len(s) and s[i]!='#':
                num+=s[i]
                i+=1
            num=int(num)
            res.append(s[i+1:i+1+num])
            i+=num+1
        return res