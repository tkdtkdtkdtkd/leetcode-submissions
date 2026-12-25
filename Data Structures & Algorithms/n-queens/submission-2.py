class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [str("." * n) for _ in range(n)]
        prev_row, top_diagonal, bottom_diagonal = 0, 0, 0

        def backtrack(c):
            nonlocal prev_row, top_diagonal, bottom_diagonal
            if c == n:
                res.append(board.copy())
                return
            for r in range(n):
                if (
                    prev_row & (1 << r)
                    or top_diagonal & (1 << (r - c + n))
                    or bottom_diagonal & (1 << (r + c))
                ):
                    continue
                board[r] = board[r][:c] + "Q" + board[r][c + 1 :]
                prev_row ^= 1 << r
                top_diagonal ^= 1 << (r - c + n)
                bottom_diagonal ^= 1 << (r + c)
                backtrack(c + 1)
                board[r] = board[r][:c] + "." + board[r][c + 1 :]
                prev_row ^= 1 << r
                top_diagonal ^= 1 << (r - c + n)
                bottom_diagonal ^= 1 << (r + c)

        backtrack(0)
        return res
