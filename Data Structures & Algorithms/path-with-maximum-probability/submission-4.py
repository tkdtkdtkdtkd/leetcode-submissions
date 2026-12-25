class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        max_prob_path=[0.0]*n
        max_prob_path[start_node]=1
        for _ in range(n-1):
            updated=False
            for i in range(len(succProb)):
                u,v=edges[i]
                p=succProb[i]
                if p*max_prob_path[u]>max_prob_path[v]:
                    max_prob_path[v]=p*max_prob_path[u]
                    updated=True
                if p*max_prob_path[v]>max_prob_path[u]:
                    max_prob_path[u]=p*max_prob_path[v]
                    updated=True
            if not updated: break
        return max_prob_path[end_node]