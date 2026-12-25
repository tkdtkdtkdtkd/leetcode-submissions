// Last updated: 12/25/2026, 4:09:49 PM
class Solution {
public:

    bool dfs(int i,vector<vector<int>>& graph,vector<int>&vis){
        for(auto adjNode:graph[i]){
            if(vis[adjNode]==vis[i]) return false;
            else if(vis[adjNode]==-1){
                vis[adjNode]=(vis[i]^1);
                if(!dfs(adjNode,graph,vis)) return false;
            }
        }
        return true;
    }

    bool isBipartite(vector<vector<int>>& graph) {
        int n=graph.size();
        vector<int>vis(n,-1);
        for(int i=0;i<n;i++){
            if(vis[i]==-1){
                vis[i]=1;
                if(!dfs(i,graph,vis)) return false;
            }
        }
        return true;
    }
};