class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        email_to_name = {}
        graph = defaultdict(list)
        
        # Step 1: Build the graph and email-to-name mapping
        for account in accounts:
            name = account[0]
            first_email = account[1]
            for email in account[1:]:
                graph[first_email].append(email)
                graph[email].append(first_email)
                email_to_name[email] = name
                
        visited = set()
        res = []
        
        # Step 2: Traverse using DFS
        for email in email_to_name:
            if email not in visited:
                stack = [email]
                visited.add(email)
                current_emails = []
                
                while stack:
                    curr = stack.pop()
                    current_emails.append(curr)
                    
                    for neighbor in graph[curr]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            stack.append(neighbor)
                
                # Step 3: Sort emails and append name
                current_emails.sort()
                res.append([email_to_name[email]] + current_emails)
                
        return res