class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        m,n=len(matrix),len(matrix[0])
        self.prefix=[[0]*n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                self.prefix[r][c]=matrix[r][c]+(self.prefix[r][c-1] if c else 0)
        for r in range(m):
            for c in range(n):
                self.prefix[r][c]+=(self.prefix[r-1][c] if r else 0)


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        full=self.prefix[row2][col2]
        top=self.prefix[row1-1][col2] if row1>0 else 0
        left=self.prefix[row2][col1-1] if col1>0 else 0
        top_left=self.prefix[row1-1][col1-1] if (row1 and col1) else 0
        return full-top-left+top_left


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)