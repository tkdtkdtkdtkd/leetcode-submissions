class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        shortest = {}
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        min_heap = [(grid[0][0], 0, 0)]  # cost,r,c
        while min_heap:
            cost, r, c = heapq.heappop(min_heap)
            if r == n - 1 and c == n - 1:
                return cost
            if (r, c) in shortest:
                continue
            shortest[(r, c)] = cost
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in shortest:
                    heapq.heappush(min_heap, (max(cost, grid[nr][nc]), nr, nc))
        return shortest[(n - 1, n - 1)]
