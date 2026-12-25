class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        l1,l2=len(text1),len(text2)
        if l2>l1: return self.longestCommonSubsequence(text2,text1)
        dp=[0]*(l2+1)
        for i in range(l1):
            new_dp=[0]*(l2+1)
            for j in range(l2):
                if text1[i]==text2[j]:
                    new_dp[j+1]=1+dp[j]
                else:
                    new_dp[j+1]=max(dp[j+1],new_dp[j])
            dp=new_dp
        return dp[l2]