class Solution {
public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>>adj(numCourses);
        for(auto &edge:prerequisites){
            int u=edge[0],v=edge[1];
            adj[v].push_back(u);
        }

        vector<int>vis(numCourses,0);
        function<bool(int)>dfs=[&](int node)->bool{
            vis[node]=1;
            for(auto adjNode:adj[node]){
                if(!vis[adjNode]){
                    if(dfs(adjNode)) return true;
                } 
                else if(vis[adjNode]==1) return true;
            }
            vis[node]=2;
            return false;
        };

        for(int i=0;i<numCourses;i++){
            if(!vis[i]) if(dfs(i)) return false;
        }
        return true;
    }
};
