class SegmentTree:
    def __init__(self,data):
        self.n=len(data)
        self.tree=[0]*(2*self.n)
        for i in range(self.n):
            self.tree[self.n+i]=data[i]
        for i in range(self.n-1,-1,-1):
            self.tree[i]=max(self.tree[i*2],self.tree[i*2+1])
    def update(self,idx,val):
        pos=idx+self.n
        self.tree[pos]=max(self.tree[pos],val)
        while pos>1:
            pos=pos>>1
            self.tree[pos]=max(self.tree[pos*2],self.tree[pos*2+1])
    def query(self,l,r):
        if l>r: return 0
        res=0
        l+=self.n
        r+=self.n+1
        while l<r:
            if l%2==1:
                res=max(res,self.tree[l])
                l+=1
            if r%2==1:
                r-=1
                res=max(res,self.tree[r])
            l=l>>1
            r=r>>1
        return res
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        sorted_unique_nums=sorted(set(nums))
        n=len(sorted_unique_nums)
        tree=SegmentTree([0]*n)
        val_to_idx={val:i for i,val in enumerate(sorted_unique_nums)}
        res=1
        for num in nums:
            idx=val_to_idx[num]
            prev_lis=tree.query(0,idx-1)
            cur_lis=1+prev_lis
            res=max(cur_lis,res)
            tree.update(idx,cur_lis)
        return res