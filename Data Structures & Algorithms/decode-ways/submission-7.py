class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp2=0
        dp1=1
        for i in range(n - 1, -1, -1):
            dp0=0
            if s[i] == "0":
                dp2=dp1
                dp1=dp0
                continue
            if 1 <= int(str(s[i])) <= 26:
                dp0 += dp1
            if i + 1 < n and 1 <= int(str(s[i] + s[i + 1])) <= 26:
                dp0 += dp2
            dp2=dp1
            dp1=dp0
        return dp1
