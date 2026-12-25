class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        dirs = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def bfs(starts):
            q = deque(starts)
            visited = set(starts)
            while q:
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and (nr,nc) not in visited
                        and heights[nr][nc] >= heights[r][c]
                    ):
                        visited.add((nr, nc))
                        q.append((nr, nc))
            return visited

        pac_stars = [(0, c) for c in range(n)] + [(r, 0) for r in range(m)]
        atl_starts = [(m - 1, c) for c in range(n)] + [(r, n - 1) for r in range(m)]
        return [[r, c] for (r, c) in (bfs(pac_stars)) & (bfs(atl_starts))]
