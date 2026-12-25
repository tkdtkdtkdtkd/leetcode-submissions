class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        graph=defaultdict(list)
        for i in range(len(edges)):
            u,v=edges[i]
            p=succProb[i]
            graph[u].append((v,p))
            graph[v].append((u,p))
        max_prob_path={}
        max_heap=[(-1,start_node)]
        while max_heap:
            prob,node=heapq.heappop(max_heap)
            prob*=-1
            if node==end_node:
                return prob
            if node in max_prob_path: continue
            max_prob_path[node]=prob
            for nei_node,nei_prob in graph[node]:
                if nei_node in max_prob_path: continue
                heapq.heappush(max_heap,(-(prob*nei_prob),nei_node))
        return 0
            
