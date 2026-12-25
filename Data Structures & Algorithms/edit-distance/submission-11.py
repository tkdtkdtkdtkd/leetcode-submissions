class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        l1, l2 = len(word1), len(word2)
        dp = [j for j in range(l2 + 1)]
        for i in range(1, l1 + 1):
            new_dp = [float("inf")] * (l2 + 1)
            new_dp[0] = 1
            for j in range(1, l2 + 1):
                if word1[i - 1] == word2[j - 1]:
                    new_dp[j] = dp[j - 1]
                else:
                    new_dp[j] = 1 + min(new_dp[j - 1], dp[j], dp[j - 1])
            dp = new_dp

        return dp[l2]
