class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        par = [i for i in range(n)]
        rank = [1] * (n)

        def find(x):
            while x!=par[x]:
                par[x]=par[par[x]]
                x=par[x]
            return par[x]

        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            if p1 == p2:
                return False
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            else:
                par[p1] = p2
                rank[p2] += rank[p1]
            return True

        email_to_acc = {}
        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in email_to_acc:
                    union(i, email_to_acc[e])
                else:
                    email_to_acc[e] = i
        email_group = defaultdict(list)
        for e, i in email_to_acc.items():
            leader = find(i)
            email_group[leader].append(e)
        res = []
        for i, emails in email_group.items():
            name = accounts[i][0]
            res.append([name] + sorted(email_group[i]))
        return res
