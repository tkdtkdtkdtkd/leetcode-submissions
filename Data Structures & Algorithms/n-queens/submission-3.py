class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board=[str('.'*n) for _ in range(n)]
        res=[]
        vis_rows,vis_top_diags,vis_bottom_diags=set(),set(),set()
        def backtrack(c):
            if c==n:
                res.append(board.copy())
                return
            for r in range(n):
                if r in vis_rows or (r-c) in vis_top_diags or (r+c) in vis_bottom_diags: continue
                board[r]=board[r][:c]+'Q'+board[r][c+1:]
                vis_rows.add(r)
                vis_top_diags.add(r-c)
                vis_bottom_diags.add(r+c)
                backtrack(c+1)
                board[r]=board[r][:c]+'.'+board[r][c+1:]
                vis_rows.remove(r)
                vis_top_diags.remove(r-c)
                vis_bottom_diags.remove(r+c)
        backtrack(0)
        return res

            