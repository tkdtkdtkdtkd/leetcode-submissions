class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m,n=len(board),len(board[0])
        visited=set()
        def dfs(i,r,c):
            if i==len(word):
                return True
            if r<0 or r==m or c<0 or c==n or (r,c) in visited or board[r][c]!=word[i]:
                return False
            visited.add((r,c))
            found=dfs(i+1,r+1,c) or dfs(i+1,r,c+1) or dfs(i+1,r-1,c) or dfs(i+1,r,c-1)
            visited.remove((r,c))
            return found
        for r in range(m):
            for c in range(n):
                if dfs(0,r,c):
                    return True
        return False