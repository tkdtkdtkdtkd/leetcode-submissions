class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        email_to_name = {}
        graph = defaultdict(list)
        for account in accounts:
            name = account[0]
            first_email = account[1]
            email_to_name[first_email] = name
            for email in account[2:]:
                graph[first_email].append(email)
                graph[email].append(first_email)
                email_to_name[email] = name
        visit = set()

        def dfs(email, current_emails):
            visit.add(email)
            current_emails.append(email)
            for nei in graph[email]:
                if nei not in visit:
                    dfs(nei, current_emails)

        res = []
        for email in email_to_name:
            current_emails = []
            if email not in visit:
                dfs(email, current_emails)
                res.append(list([email_to_name[email]] + sorted(current_emails)))
        return res
