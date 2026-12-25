class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        start,last=days[0],days[-1]
        cache=[-1]*(last+1)
        st=set(days)
        def dfs(i):
            if i>last: return 0
            while i not in st: i+=1
            if cache[i]!=-1: return cache[i]
            cache[i]=min(costs[0]+dfs(i+1),costs[1]+dfs(i+7),costs[2]+dfs(i+30))
            return cache[i]

        return dfs(start)