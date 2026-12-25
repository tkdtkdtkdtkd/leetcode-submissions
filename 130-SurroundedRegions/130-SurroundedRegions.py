# Last updated: 12/25/2026, 4:15:33 PM
class DSU:
    def __init__(self,n):
        self.par=[i for i in range(n)]
        self.size=[0]*n
    def find(self,x):
        while x!=self.par[x]:
            self.par[x]=self.par[self.par[x]]
            x=self.par[x]
        return x
    def union(self,x1,x2):
        p1,p2=self.find(x1),self.find(x2)
        if p1==p2:
            return False
        if self.size[p1]>=self.size[p2]:
            self.par[p2]=p1
            self.size[p1]+=self.size[p2]
        else:
            self.par[p1]=p2
            self.size[p2]+=self.size[p1]
        return True
    def is_connected(self,x1,x2):
        return self.find(x1)==self.find(x2)

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m,n=len(board),len(board[0])
        dsu=DSU(m*n+1)
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        for r in range(m):
            for c in range(n):
                if board[r][c]!='O': continue
                if r==0 or r==m-1 or c==0 or c==n-1:
                    dsu.union(r*n+c,m*n)
                else:
                    for dr,dc in dirs:
                        nr,nc=r+dr,c+dc
                        if board[nr][nc]=='O':
                            dsu.union(r*n+c,nr*n+nc)
        for r in range(m):
            for c in range(n):
                if board[r][c]!='O': continue
                if not dsu.is_connected(r*n+c,m*n): board[r][c]='X'