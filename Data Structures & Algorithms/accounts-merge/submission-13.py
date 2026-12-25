class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph=defaultdict(list)
        email_to_name={}
        for account in accounts:
            name=account[0]
            first_email=account[1]
            email_to_name[first_email]=name
            for email in account[2:]:
                graph[email].append(first_email)
                graph[first_email].append(email)
                email_to_name[email]=name
        visit=set()
        def dfs(email,current_emails):
            visit.add(email)
            current_emails.append(email)
            for nei in graph[email]:
                if nei not in visit:
                    dfs(nei,current_emails)
        res=[]
        for email,name in email_to_name.items():
            current_emails=[]
            if email not in visit:
                dfs(email,current_emails)
                res.append([name]+sorted(current_emails))
        return res
