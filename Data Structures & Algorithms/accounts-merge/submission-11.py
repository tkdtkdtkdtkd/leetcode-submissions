class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n=len(accounts)
        graph=defaultdict(list)
        email_to_name={}
        for account in accounts:
            name,first_email=account[0],account[1]
            email_to_name[first_email]=name
            for email in account[2:]:
                graph[first_email].append(email)
                graph[email].append(first_email)
                email_to_name[email]=name
        visit=set()
        def dfs(email,current_emails):
            current_emails.append(email)
            for nei_email in graph[email]:
                if nei_email not in visit:
                    visit.add(nei_email)
                    dfs(nei_email,current_emails)
        res=[]
        for email in email_to_name:
            current_emails=[]
            if email not in visit:
                visit.add(email)
                dfs(email,current_emails)
                res.append([email_to_name[email]]+sorted(current_emails.copy()))
        return res
