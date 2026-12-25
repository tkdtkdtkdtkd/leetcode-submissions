class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        graph = defaultdict(list)
        email_to_name={}
        for account in accounts:
            email1=account[1]
            email_to_name[email1]=account[0]
            for email in account[2:]:
                graph[email].append(email1)
                graph[email1].append(email)
                email_to_name[email]=account[0]
        visited=set()
        def dfs(email,current_emails):
            if email in visited:
                return
            current_emails.append(email)
            visited.add(email)
            for nei in graph[email]:
                if nei not in visited:
                    dfs(nei,current_emails)
        res=[]
        for email in email_to_name:
            current_emails=[]
            if email not in visited:
                dfs(email,current_emails)
                res.append(list([email_to_name[email]]+sorted(current_emails)))
        return res