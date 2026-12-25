class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [str("." * n) for _ in range(n)]
        prev_row,top_diagonal,bottom_diagonal=set(),set(),set()

        def backtrack(c):
            if c == n:
                res.append(board.copy())
                return
            for r in range(n):
                if r in prev_row or (r-c) in top_diagonal or (r+c) in bottom_diagonal:
                    continue
                board[r] = board[r][:c] + "Q" + board[r][c + 1 :]
                prev_row.add(r)
                top_diagonal.add(r-c)
                bottom_diagonal.add(r+c)
                backtrack(c + 1)
                board[r] = board[r][:c] + "." + board[r][c + 1 :]
                prev_row.remove(r)
                top_diagonal.remove(r-c)
                bottom_diagonal.remove(r+c)

        backtrack(0)
        return res
