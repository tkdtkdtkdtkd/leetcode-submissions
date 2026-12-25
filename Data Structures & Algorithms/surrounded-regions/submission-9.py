class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        for r in range(m):
            for c in range(n):
                if board[r][c] == "O":
                    board[r][c] = "W"
        q = deque()
        for r in range(m):
            for c in range(n):
                if (r == 0 or c == 0 or r == m - 1 or c == n - 1) and board[r][c] == "W":
                    q.append((r, c))
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        while q:
            r,c=q.popleft()
            board[r][c]='O'
            for dr,dc in dirs:
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n and board[nr][nc]=='W':
                    q.append((nr,nc))

        for r in range(m):
            for c in range(n):
                if board[r][c] == "W":
                    board[r][c] = "X"
