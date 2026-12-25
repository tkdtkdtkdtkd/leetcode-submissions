class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>>adj(numCourses);
        vector<int>inDegree(numCourses,0);
        for(auto &edge:prerequisites){
            int u=edge[0],v=edge[1];
            adj[v].push_back(u);
            inDegree[u]++;
        }

        queue<int>q;
        for(int i=0;i<numCourses;i++){
            if(inDegree[i]==0) q.push(i);
        }
        vector<int>ans;
        while(!q.empty()){
            int node=q.front();
            q.pop();
            ans.push_back(node);
            for(auto adjNode:adj[node]){
                inDegree[adjNode]--;
                if(inDegree[adjNode]==0) q.push(adjNode);
            }
        }
        if(ans.size()==numCourses) return ans;
        else return {};
    }
};
