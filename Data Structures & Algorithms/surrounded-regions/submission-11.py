class DSU:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x

    def union(self, x1, x2):
        n1, n2 = self.find(x1), self.find(x2)
        if n1 == n2:
            return False
        if self.rank[n1] >= self.rank[n2]:
            self.par[n2] = n1
            self.rank[n1] += self.rank[n2]
        else:
            self.par[n1] = n2
            self.rank[n2] += self.rank[n1]
        return True

    def is_connected(self, x1, x2):
        return self.find(x1) == self.find(x2)


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        dsu = DSU(m * n + 1)
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for r in range(m):
            for c in range(n):
                if board[r][c] != "O":
                    continue
                if r == 0 or c == 0 or r == m - 1 or c == n - 1:
                    dsu.union(m * n, r * n + c)
                else:
                    for dr, dc in dirs:
                        nr, nc = r + dr, c + dc
                        if board[nr][nc] == "O":
                            dsu.union(r * n + c, nr * n + nc)
        for r in range(m):
            for c in range(n):
                if board[r][c] == "O" and not dsu.is_connected(r * n + c, m * n):
                    board[r][c] = "X"
