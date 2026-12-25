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
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        dsu=DSU(len(accounts))
        email_to_acc_id={}
        for i,account in enumerate(accounts):
            for email in account[1:]:
                if email in email_to_acc_id:
                    dsu.union(i,email_to_acc_id[email])
                else: email_to_acc_id[email]=i
        acc_to_email=defaultdict(list)
        for email,i in email_to_acc_id.items():
            i=dsu.find(i)
            acc_to_email[i].append(email)
        res=[]
        for i,emails in acc_to_email.items():
            res.append([accounts[i][0]]+sorted(emails))
        return res
