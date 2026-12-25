class SegmentTrees:
    def __init__(self,data):
        self.n=len(data)
        self.tree=[0]*(2*self.n)
        for i in range(self.n):
            self.tree[i+self.n]=data[i]
        for i in range(self.n-1,0,-1):
            self.tree[i]=max(self.tree[i*2],self.tree[i*2+1])
    def query(self,l,r):
        l=self.n+l
        r=self.n+r+1
        res=-float("inf")
        while l<r:
            if l%2:
                res=max(res,self.tree[l])
                l+=1
            if r%2:
                r-=1
                res=max(res,self.tree[r])
            l//=2
            r//=2
        return res

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        tree=SegmentTrees(nums)
        res=[]
        for i in range(len(nums)-k+1):
            res.append(tree.query(i,i+k-1))
        return res