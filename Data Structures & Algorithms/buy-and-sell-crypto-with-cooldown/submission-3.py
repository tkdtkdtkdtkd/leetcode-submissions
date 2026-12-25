class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        cache={}
        def helper(i,bought):
            if i>=n: return 0
            if (i,bought) in cache: return cache[(i,bought)]
            nothing=helper(i+1,bought)
            if bought:
                cache[(i,bought)]=max(helper(i+2,False)+prices[i],nothing)
            else:
                cache[(i,bought)]=max(helper(i+1,True)-prices[i],nothing)
            return cache[(i,bought)]
        return helper(0,False)
