# Last updated: 12/25/2026, 4:11:31 PM
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj=defaultdict(list)
        for i in range(len(equations)):
            a,b=equations[i]
            value=values[i]
            adj[a].append([b,value])
            adj[b].append([a,1/value])
        res=[]
        for u,v in queries:
            if u not in adj or v not in adj:
                res.append(-1.0)
                continue
            visit={u}
            q=deque([(u,1.0)])
            found=False
            while q:
                num,product=q.popleft()
                if num==v:
                    res.append(product)
                    found=True
                    break
                for nei,p in adj[num]:
                    if nei not in visit:
                        visit.add(nei)
                        q.append((nei,product*p))
            if not found: res.append(-1)
        return res
            


