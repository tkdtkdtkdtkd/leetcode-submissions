class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        m,n=len(matrix),len(matrix[0])
        self.prefix=[[0]*(n+1) for _ in range(m+1)]
        for r in range(m):
            prev=0
            for c in range(n):
                prev+=matrix[r][c]
                above=self.prefix[r][c+1]
                self.prefix[r+1][c+1]=prev+above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        full=self.prefix[row2+1][col2+1]
        top=self.prefix[row1][col2+1] 
        left=self.prefix[row2+1][col1] 
        top_left=self.prefix[row1][col1] 
        return full-top-left+top_left


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)