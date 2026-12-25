class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m,n=len(matrix),len(matrix[0])
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        in_degree=[[0]*n for _ in range(m)]
        q=deque()
        for r in range(m):
            for c in range(n):
                for dr,dc in dirs:
                    nr,nc=r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n and matrix[nr][nc]<matrix[r][c]:
                        in_degree[r][c]+=1
        for r in range(m):
            for c in range(n):
                if in_degree[r][c]==0: q.append((r,c))
        res=0
        while q:
            for _ in range(len(q)):
                r,c=q.popleft()
                for dr,dc in dirs:
                    nr,nc=r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n and matrix[nr][nc]>matrix[r][c]:
                        in_degree[nr][nc]-=1
                        if in_degree[nr][nc]==0:
                            q.append((nr,nc))
            res+=1
        return res
        