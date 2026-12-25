class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ogColor = image[sr][sc]
        m, n = len(image), len(image[0])
        if ogColor == color:
            return image

        def dfs(r, c):
            dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc
                if nr >= 0 and nr < m and nc >= 0 and nc < n and image[nr][nc] == ogColor:
                    image[nr][nc] = color
                    dfs(nr, nc)

        image[sr][sc] = color
        dfs(sr, sc)
        return image
