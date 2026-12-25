class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res=[]
        m,n=len(matrix),len(matrix[0])
        t,b,l,r=0,m-1,0,n-1
        while True:
                for j in range(l,r+1):
                    res.append(matrix[t][j])
                t+=1
                if t>b: break
                for i in range(t,b+1):
                    res.append(matrix[i][r])
                r-=1
                if l>r: break
                for j in range(r,l-1,-1):
                    res.append(matrix[b][j])
                b-=1
                if t>b: break
                for i in range(b,t-1,-1):
                    res.append(matrix[i][l])
                l+=1
                if l>r: break
        return res