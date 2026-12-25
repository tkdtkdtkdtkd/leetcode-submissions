// Last updated: 12/25/2026, 4:09:44 PM
class Solution {
public:
    vector<int> eventualSafeNodes(vector<vector<int>>& graph) {
        int n=graph.size();
        vector<vector<int>>rev_graph(n);
        vector<int>outDegree(n);
        for(int i=0;i<n;i++){
            for(auto j:graph[i]){
                rev_graph[j].push_back(i);
                outDegree[i]++;
            }
        }
        queue<int>q;
        for(int i=0;i<n;i++){
            if(outDegree[i]==0) q.push(i);
        }
        vector<int>ans;
        while(!q.empty()){
            int node=q.front(); q.pop();
            ans.push_back(node);
            for(auto adjNode:rev_graph[node]){
                outDegree[adjNode]--;
                if(outDegree[adjNode]==0) q.push(adjNode);
            }
        }
        sort(ans.begin(),ans.end());
        return ans;
    }
};