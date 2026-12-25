class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        par = [i for i in range(n)]
        rank = [0] * n

        def find(x):
            while x != par[x]:
                par[x] = par[par[x]]
                x = par[x]
            return x

        def union(x1, x2):
            p1, p2 = find(x1), find(x2)
            if p1 == p2:
                return
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            else:
                par[p1] = p2
                rank[p2] += rank[p1]
            return

        email_to_acc_id = {}
        for idx, account in enumerate(accounts):
            for email in account[1:]:
                if email in email_to_acc_id:
                    union(idx, email_to_acc_id[email])
                else:
                    email_to_acc_id[email] = idx
        acc_id_to_emails = defaultdict(list)
        for email, acc_id in email_to_acc_id.items():
            acc_id=find(acc_id)
            acc_id_to_emails[acc_id].append(email)
        res = []
        for acc_id, emails in acc_id_to_emails.items():
            res.append(list([accounts[acc_id][0]] + sorted(emails)))
        return res
