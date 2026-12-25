class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [str("." * n) for _ in range(n)]

        def check_if_valid_pos(r, c):
            for prev_c in range(c):
                if board[r][prev_c] == "Q":
                    return False
            row, col = r, c
            while row >= 0 and col >= 0:
                if board[row][col] == "Q":
                    return False
                row -= 1
                col -= 1
            row, col = r, c
            while 0 <= row < n and col >= 0:
                if board[row][col] == "Q":
                    return False
                row += 1
                col -= 1
            return True

        def backtrack(c):
            if c == n:
                res.append(board.copy())
                return
            for r in range(n):
                if check_if_valid_pos(r, c):
                    board[r] = board[r][:c] + "Q" + board[r][c + 1 :]
                    backtrack(c + 1)
                    board[r] = board[r][:c] + "." + board[r][c + 1 :]

        backtrack(0)
        return res
