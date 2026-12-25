class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse=True)
        adj = defaultdict(list)
        for air1, air2 in tickets:
            adj[air1].append(air2)
        res = []

        def dfs(air):
            while adj[air]:
                dfs(adj[air].pop())
            res.append(air)

        dfs("JFK")
        return res[::-1]
