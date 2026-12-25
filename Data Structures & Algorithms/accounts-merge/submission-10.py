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
        return False
    def is_connected(self,x1,x2):
        return self.find(x1)==self.find(x2)

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n=len(accounts)
        dsu=DSU(n)
        email_to_acc_id={}
        for acc_id,account in enumerate(accounts):
            for email in account[1:]:
                if email in email_to_acc_id:
                    dsu.union(acc_id,email_to_acc_id[email])
                else:
                    email_to_acc_id[email]=acc_id
        acc_id_to_email=defaultdict(list)
        for email,acc_id in email_to_acc_id.items():
            acc_id=dsu.find(acc_id)
            acc_id_to_email[acc_id].append(email)
        return [[accounts[i][0]]+sorted(emails) for i,emails in acc_id_to_email.items()]