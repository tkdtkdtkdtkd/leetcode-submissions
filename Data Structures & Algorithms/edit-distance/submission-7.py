class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        cache = [[-1] * (len(word2)) for _ in range(len(word1))]

        def backtrack(i, j):
            if j == len(word2):
                return len(word1) - i
            if i == len(word1):
                return len(word2) - j
            if cache[i][j] != -1:
                return cache[i][j]
            if word1[i] == word2[j]:
                cache[i][j] = backtrack(i + 1, j + 1)
                return backtrack(i + 1, j + 1)
            insert = backtrack(i, j + 1)
            delete = backtrack(i + 1, j)
            replace = backtrack(i + 1, j + 1)
            cache[i][j] = 1 + min(insert, delete, replace)
            return cache[i][j]

        #return backtrack(0, 0)

        """
        dp[i][j] represents the min number of ops to make word1 till i == word2 till j
        1 to m and n
        if word1[i-1]==word2[j-1]:
            dp[i][j]=dp[i-1][j-1]
        dp[i][j]=1+min(dp[i][j-1],dp[i-1][j],dp[i-1][j-1])
        """
        l1,l2=len(word1),len(word2)
        dp=[[float("inf")]*(l2+1) for _ in range(l1+1)]
        for i in range(l1+1): dp[i][0]=1
        for j in range(l2+1): dp[0][j]=j
        for i in range(1,l1+1):
            for j in range(1,l2+1):
                if word1[i-1]==word2[j-1]:
                    dp[i][j]=dp[i-1][j-1]
                else:
                    dp[i][j]=1+min(dp[i][j-1],dp[i-1][j],dp[i-1][j-1])

        return dp[l1][l2]
        
