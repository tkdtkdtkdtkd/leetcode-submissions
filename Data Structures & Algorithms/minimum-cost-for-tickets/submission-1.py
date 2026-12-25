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



        dp=[0]*(last+1)
        for i in range(last+1):
            if i not in st:
                dp[i]=dp[i-1]
                continue
            one_day_pass=costs[0]+(dp[i-1] if i>0 else 0)
            seven_day_pass=costs[1]+(dp[i-7] if i>6 else 0)
            thirty_day_pass=costs[2]+(dp[i-30] if i>29 else 0)
            dp[i]=min(one_day_pass,seven_day_pass,thirty_day_pass)
        return dp[last]