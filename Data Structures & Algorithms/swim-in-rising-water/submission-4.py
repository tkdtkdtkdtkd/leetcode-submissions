class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        min_val, max_val = float("inf"), -float("inf")
        for row in grid:
            max_val = max(max_val, max(row))
            min_val = min(min_val, min(row))
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        l, r = min_val, max_val
        visit = set()

        def dfs(r, c, m):
            if r == n - 1 and c == n - 1:
                return True
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visit and grid[nr][nc] <= m:
                    visit.add((nr, nc))
                    if dfs(nr, nc, m):
                        return True
            return False

        while l < r:
            m = (l + r) // 2
            if grid[0][0] <= m:
                visit.add((0, 0))
                if dfs(0, 0, m):
                    r = m
                else:
                    l = m + 1
                visit.clear()
            else:
                l = m + 1
        return r
