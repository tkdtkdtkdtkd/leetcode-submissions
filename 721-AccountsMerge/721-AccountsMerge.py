# Last updated: 12/25/2026, 4:09:56 PM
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
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        dsu=DSU(len(accounts))
        email_to_account_id={}
        for i,account in enumerate(accounts):
            for email in account[1:]:
                if email not in email_to_account_id:
                    email_to_account_id[email]=i
                else:
                    dsu.union(email_to_account_id[email],i)
        account_id_to_email=defaultdict(list)
        for email,account_id in email_to_account_id.items():
            account_id=dsu.find(account_id)
            account_id_to_email[account_id].append(email)
        res=[]
        for account_id,emails in account_id_to_email.items():
            name=accounts[account_id][0]
            res.append([name]+(sorted(emails)))
        return res
        