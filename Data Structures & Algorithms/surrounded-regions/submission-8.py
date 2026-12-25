class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m,n=len(board),len(board[0])
        for r in range(m):
            for c in range(n):
                if board[r][c]=='O':
                    board[r][c]='W'
        def dfs(r,c):
            if r<0 or r==m or c<0 or c==n or board[r][c]!='W':
                return
            board[r][c]='O'
            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r-1,c)
            dfs(r,c-1)
        for r in range(m):
            for c in range(n):
                if (r==0 or c==0 or r==m-1 or c==n-1) and board[r][c]=='W':
                    dfs(r,c)
        for r in range(m):
            for c in range(n):
                if board[r][c]=='W':
                    board[r][c]='X'
                    