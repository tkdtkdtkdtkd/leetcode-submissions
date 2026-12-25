class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        cache=[[-1]*(len(word2)) for _ in range(len(word1))]
        def backtrack(i,j):
            if j==len(word2):
                return len(word1)-i
            if i==len(word1):
                return len(word2)-j
            if cache[i][j]!=-1: return cache[i][j]
            if word1[i]==word2[j]: 
                cache[i][j]=backtrack(i+1,j+1)
                return backtrack(i+1,j+1)
            insert=backtrack(i,j+1)
            delete=backtrack(i+1,j)
            replace=backtrack(i+1,j+1)
            cache[i][j]=1+min(insert,delete,replace)
            return cache[i][j]
        return backtrack(0,0)

